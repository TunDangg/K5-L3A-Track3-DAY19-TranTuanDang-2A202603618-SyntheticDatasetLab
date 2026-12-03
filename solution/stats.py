"""In ra MỌI con số dùng trong README, tính từ graded.jsonl. Không chép số bằng tay.

  python3 stats.py --dir data      -> in markdown, ghi data/stats.md và data/stats.json
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path


def pct(a, b):
    return f"{a / b:.1%}" if b else "n/a"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="data")
    args = ap.parse_args()
    d = Path(args.dir)
    G = [json.loads(l) for l in (d / "graded.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    n_pairs = sum(1 for _ in (d / "dpo_pairs.jsonl").open(encoding="utf-8"))
    n_kept = sum(1 for _ in (d / "kept.jsonl").open(encoding="utf-8"))

    n = len(G)
    passed = sum(g["pass_now"] for g in G)
    dup = sum(g["duplicate"] for g in G)
    errors = sum(g["reason_now"] == "model_error" for g in G)
    regraded_changed = sum(g["pass"] != g["pass_now"] for g in G)
    assert n_kept == passed - dup, "kept.jsonl không khớp graded.jsonl, chạy lại filter.py"

    per_task = defaultdict(list)
    for g in G:
        per_task[g["task_id"]].append(g["pass_now"])
    k_dist = Counter(len(v) for v in per_task.values())
    t_any = sum(any(v) for v in per_task.values())
    t_all = sum(all(v) for v in per_task.values())
    t_none = sum(not any(v) for v in per_task.values())
    t_mixed = len(per_task) - t_all - t_none

    def table(key):
        agg = defaultdict(lambda: [0, 0])
        for g in G:
            agg[g[key]][0] += g["pass_now"]
            agg[g[key]][1] += 1
        return {str(k): {"pass": p, "n": t, "rate": round(p / t, 4)} for k, (p, t) in sorted(agg.items())}

    S = {
        "models": dict(Counter(g["model"] for g in G)),
        "backends": dict(Counter(g["backend"] for g in G)),
        "temperatures": dict(Counter(str(g["temperature"]) for g in G)),
        "prompt_versions": dict(Counter(g.get("prompt_version", "p1") for g in G)),
        "seeds": [min(g["seed"] for g in G), max(g["seed"] for g in G)],
        "attempts_total": n, "tasks": len(per_task), "k_per_task": dict(k_dist),
        "model_errors": errors, "pass": passed, "pass_rate": round(passed / n, 4),
        "duplicates_removed": dup, "kept": n_kept, "rejected": n - passed,
        "reject_reasons": dict(Counter(g["reason_now"] for g in G if not g["pass_now"]).most_common()),
        "tasks_with_any_pass": t_any, "tasks_mixed": t_mixed, "tasks_all_pass": t_all, "tasks_all_fail": t_none,
        "dpo_pairs": n_pairs, "verdict_changed_on_regrade": regraded_changed,
        "by_difficulty": table("difficulty"), "by_template": table("template"),
        "verifier": sorted({g["regraded_by"] for g in G}),
    }
    (d / "stats.json").write_text(json.dumps(S, ensure_ascii=False, indent=2), encoding="utf-8")

    L = []
    if "mock" in S["backends"]:
        L += ["> ⚠️ **DỮ LIỆU MOCK** — model giả lập để test pipeline. Không dùng các số này trong README.", ""]
    L += [
        f"# Số liệu ({args.dir}/)", "",
        f"- Model: {S['models']} · backend {S['backends']} · temperature {S['temperatures']} · prompt {S['prompt_versions']}",
        f"- Seed {S['seeds'][0]}–{S['seeds'][1]} · {S['tasks']} task · lượt/task {S['k_per_task']}",
        f"- **{n} lượt → {passed} PASS ({pct(passed, n)}) → {n_kept} giữ lại sau dedupe** "
        f"({dup} bản trùng bị bỏ)",
        f"- Lỗi gọi model (tính FAIL): {errors}",
        f"- Verdict thay đổi khi chấm lại bằng {', '.join(S['verifier'])}: {regraded_changed}",
        "", "## Theo task", "",
        f"- Có ít nhất một PASS (dùng cho SFT): {t_any}/{len(per_task)} ({pct(t_any, len(per_task))})",
        f"- Có cả PASS lẫn FAIL (tín hiệu DPO/RL): {t_mixed} ({pct(t_mixed, len(per_task))}) → {n_pairs} cặp DPO",
        f"- Toàn PASS: {t_all} · toàn FAIL: {t_none}",
        "", "## Lý do bị loại", "", "| Lý do | Số lượt | % trên tổng lượt |", "|---|---|---|",
    ]
    L += [f"| {r} | {c} | {pct(c, n)} |" for r, c in S["reject_reasons"].items()]
    for title, key in [("Theo độ khó", "by_difficulty"), ("Theo template", "by_template")]:
        L += ["", f"## {title}", "", "| | PASS / lượt | pass rate |", "|---|---|---|"]
        L += [f"| {k} | {v['pass']}/{v['n']} | {v['rate']:.1%} |" for k, v in S[key].items()]
    md = "\n".join(L) + "\n"
    (d / "stats.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
