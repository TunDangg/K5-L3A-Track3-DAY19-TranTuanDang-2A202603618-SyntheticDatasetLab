"""Chấm lại toàn bộ raw.jsonl bằng verifier HIỆN TẠI, dedupe, rồi tách kept / rejected.

  python3 filter.py --raw data/raw.jsonl --out-dir data

Đầu ra:
  graded.jsonl            mọi lượt + verdict hiện tại + cờ duplicate (stats.py đọc file này)
  kept.jsonl              mẫu PASS sau dedupe, dạng messages dùng được cho SFT
  rejected.jsonl          mọi lượt FAIL kèm lý do
  dpo_pairs.jsonl         mỗi task có cả PASS lẫn FAIL -> một cặp (chosen, rejected)
  rejected_examples.md    vài mẫu bị loại cho mỗi lý do, để người đọc xem verifier bắt được gì
"""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

from env import generate_task
from verifier import VERIFIER_VERSION, clean_output, verify


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", clean_output(text).lower()).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="data/raw.jsonl")
    ap.add_argument("--out-dir", default="data")
    ap.add_argument("--examples-per-reason", type=int, default=3)
    args = ap.parse_args()
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    raw = [json.loads(l) for l in Path(args.raw).read_text(encoding="utf-8").splitlines() if l.strip()]
    tasks = {}
    seen = set()
    graded, kept, rejected = [], [], []
    by_task = defaultdict(lambda: {"pass": [], "fail": []})

    for r in raw:
        key_t = (r["seed"], json.dumps(r.get("gen_args") or {}, sort_keys=True))
        if key_t not in tasks:
            tasks[key_t] = generate_task(r["seed"], **(r.get("gen_args") or {}))
        task = tasks[key_t]
        assert task.answer == r["answer"], f"đáp án lệch với environment: {r['task_id']}"

        v = verify(r["output"], task.answer, r.get("error"))
        g = dict(r, pass_now=v.passed, reason_now=v.reason, parsed=v.value,
                 regraded_by=VERIFIER_VERSION, duplicate=False)
        if v.passed:
            k = (r["task_id"], norm(r["output"]))
            if k in seen:
                g["duplicate"] = True
            else:
                seen.add(k)
                kept.append({
                    "id": f"{r['task_id']}-a{r['attempt']}",
                    "messages": [{"role": "user", "content": r["prompt"]},
                                 {"role": "assistant", "content": clean_output(r["output"])}],
                    "answer": task.answer, "template": task.template, "difficulty": task.difficulty,
                    "model": r["model"], "temperature": r["temperature"], "verifier": VERIFIER_VERSION,
                })
                by_task[r["task_id"]]["pass"].append(r)
        else:
            rejected.append({"id": f"{r['task_id']}-a{r['attempt']}", "task_id": r["task_id"],
                             "template": task.template, "difficulty": task.difficulty, "answer": task.answer,
                             "reason": v.reason, "parsed": v.value, "output": r["output"],
                             "error": r.get("error"), "model": r["model"]})
            if v.reason not in ("model_error", "empty_output"):
                by_task[r["task_id"]]["fail"].append(r)
        graded.append(g)

    pairs = []
    for tid, d in sorted(by_task.items()):
        if d["pass"] and d["fail"]:
            c, rj = d["pass"][0], d["fail"][0]
            pairs.append({"task_id": tid, "prompt": c["prompt"],
                          "chosen": clean_output(c["output"]), "rejected": clean_output(rj["output"])})

    def dump(name, rows):
        with (out / name).open("w", encoding="utf-8") as f:
            for row in rows:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")

    dump("graded.jsonl", graded)
    dump("kept.jsonl", kept)
    dump("rejected.jsonl", rejected)
    dump("dpo_pairs.jsonl", pairs)

    by_reason = defaultdict(list)
    for r in rejected:
        by_reason[r["reason"]].append(r)
    md = [f"# Mẫu bị loại (verifier {VERIFIER_VERSION})", ""]
    for reason, rows in sorted(by_reason.items(), key=lambda x: -len(x[1])):
        md += [f"## {reason} ({len(rows)} lượt)", ""]
        for r in rows[: args.examples_per_reason]:
            text = (r["output"] or r.get("error") or "(rỗng)").strip()
            if len(text) > 600:
                text = text[:300] + "\n…\n" + text[-250:]
            md += [f"**{r['id']}** · {r['template']} d={r['difficulty']} · đáp án {r['answer']} · "
                   f"đọc được: {r['parsed']}", "", "```text", text, "```", ""]
    (out / "rejected_examples.md").write_text("\n".join(md), encoding="utf-8")

    print(f"{len(raw)} lượt -> kept {len(kept)} · rejected {len(rejected)} · "
          f"duplicate {sum(g['duplicate'] for g in graded)} · dpo_pairs {len(pairs)} -> {out}/")


if __name__ == "__main__":
    main()
