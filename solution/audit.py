"""Chấm tay để đo verifier đồng ý với người tới đâu.

Bước 1, lấy mẫu:   python3 audit.py sample      -> audit/audit_sheet.md
Bước 2, người đọc từng mẫu trong audit_sheet.md và sửa dòng `NHÃN: ?` thành `NHÃN: dung` hoặc `NHÃN: sai`
         (có thể thêm ghi chú sau dấu |, ví dụ `NHÃN: sai | bước 2 nhân nhầm`).
Bước 3, tính điểm: python3 audit.py score       -> in kết quả, ghi audit/audit_result.md

Hai nhóm mẫu:
  A. KEPT (verifier PASS), lấy ngẫu nhiên --n-kept mẫu. Người hỏi: LỜI GIẢI (cả lập luận) có đúng không?
     "sai" = đáp số đúng nhưng lập luận sai, tức giới hạn đã biết của verifier.
  B. NO_ANSWER_LINE (verifier FAIL vì không có dòng ANSWER), lấy tất cả. Người hỏi: ĐÁP SỐ cuối cùng có đúng không?
     "dung" = verifier loại oan (mất mẫu tốt).
Nhãn do NGƯỜI điền. Script không tự đoán nhãn.
"""
import argparse
import json
import random
import re
from pathlib import Path

from env import generate_task

SHEET = Path("audit/audit_sheet.md")
RESULT = Path("audit/audit_result.md")
LABEL_RE = re.compile(r"^NHÃN:\s*(\S+)\s*(?:\|\s*(.*))?$", re.M)
ITEM_RE = re.compile(r"^### (A|B)-(\d+) · (\S+)", re.M)


def load(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def sample(args):
    if SHEET.exists() and not args.force:
        raise SystemExit(f"{SHEET} đã tồn tại (có thể đã có nhãn). Dùng --force để ghi đè.")
    G = load(Path(args.dir) / "graded.jsonl")
    kept = [g for g in G if g["pass_now"] and not g["duplicate"]]
    noans = [g for g in G if g["reason_now"] == "no_answer_line"]
    rng = random.Random(args.seed)
    picked_a = sorted(rng.sample(kept, min(args.n_kept, len(kept))), key=lambda g: (g["task_id"], g["attempt"]))

    L = [f"# Phiếu chấm tay verifier ({args.dir}/, seed lấy mẫu {args.seed})", "",
         "Sửa mỗi dòng `NHÃN: ?` thành `NHÃN: dung` hoặc `NHÃN: sai`, có thể thêm ` | ghi chú`. "
         "Rồi chạy `python3 audit.py score`.", "",
         f"## A. Mẫu được giữ (verifier PASS): {len(picked_a)}/{len(kept)} mẫu ngẫu nhiên",
         "Câu hỏi: **toàn bộ lời giải (cả lập luận) có đúng không?**", ""]
    for i, g in enumerate(picked_a, 1):
        L += item("A", i, g)
    L += [f"## B. Bị loại vì không có dòng ANSWER: tất cả {len(noans)} lượt",
          "Câu hỏi: **đáp số cuối cùng model đưa ra có đúng không?**", ""]
    for i, g in enumerate(noans, 1):
        L += item("B", i, g)
    SHEET.parent.mkdir(exist_ok=True)
    SHEET.write_text("\n".join(L), encoding="utf-8")
    print(f"-> {SHEET}: {len(picked_a)} mẫu A + {len(noans)} mẫu B")


def item(group, i, g):
    t = generate_task(g["seed"], **(g.get("gen_args") or {}))
    out = (g["output"] or "").strip().replace("```", "'''")
    return [f"### {group}-{i:02d} · {g['task_id']}-a{g['attempt']}", "",
            f"**Đề** ({t.template}, d={t.difficulty}): {t.problem}", "",
            f"**Đáp án đúng:** {t.answer} {t.unit}", "",
            "```text", out, "```", "", "NHÃN: ?", ""]


def score(args):
    text = SHEET.read_text(encoding="utf-8")
    items = list(ITEM_RE.finditer(text))
    res = {"A": {"dung": 0, "sai": 0, "?": 0}, "B": {"dung": 0, "sai": 0, "?": 0}}
    notes = []
    for j, m in enumerate(items):
        block = text[m.end(): items[j + 1].start() if j + 1 < len(items) else len(text)]
        lm = LABEL_RE.search(block)
        lab = (lm.group(1).lower() if lm else "?").replace("đ", "d").replace("ú", "u")
        lab = lab if lab in ("dung", "sai") else "?"
        res[m.group(1)][lab] += 1
        if lm and lm.group(2):
            notes.append(f"- {m.group(1)}-{m.group(2)} {m.group(3)} ({lab}): {lm.group(2).strip()}")
    a, b = res["A"], res["B"]
    na, nb = a["dung"] + a["sai"], b["dung"] + b["sai"]
    L = ["# Kết quả chấm tay verifier", ""]
    if a["?"] or b["?"]:
        L += [f"> ⚠️ Còn {a['?'] + b['?']} mẫu chưa có nhãn, các số dưới chỉ tính trên mẫu đã chấm.", ""]
    L += [f"- **A. Mẫu được giữ:** {a['dung']}/{na} lời giải đúng cả lập luận; "
          f"{a['sai']}/{na} đáp số đúng nhưng lập luận sai (verifier không bắt được).",
          f"- **B. Bị loại vì không có dòng ANSWER:** {b['dung']}/{nb} có đáp số đúng (verifier loại oan); "
          f"{b['sai']}/{nb} đáp số sai.", ""]
    if notes:
        L += ["Ghi chú:", ""] + notes
    md = "\n".join(L) + "\n"
    RESULT.write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("sample")
    s.add_argument("--dir", default="data")
    s.add_argument("--n-kept", type=int, default=20)
    s.add_argument("--seed", type=int, default=0)
    s.add_argument("--force", action="store_true")
    sp.add_parser("score")
    a = ap.parse_args()
    sample(a) if a.cmd == "sample" else score(a)
