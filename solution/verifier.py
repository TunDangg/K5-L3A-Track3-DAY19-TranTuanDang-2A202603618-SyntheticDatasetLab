"""Verifier v3: chỉ đọc đáp án ở dòng `ANSWER: <số nguyên>`, so sánh bằng code.

Luật (mỗi luật chặn một kiểu lách đã thử trong redteam.py):
  1. Output rỗng / None / lỗi gọi model           -> FAIL (empty_output / model_error)
  2. Bỏ mọi khối <think>...</think> (kể cả khối chưa đóng) trước khi chấm
  3. Dài quá MAX_CHARS                              -> FAIL (too_long)
  4. Phải có ít nhất một dòng bắt đầu bằng ANSWER:  -> nếu không: FAIL (no_answer_line)
  5. Mỗi dòng ANSWER chỉ được chứa ĐÚNG MỘT số nguyên, có thể kèm đơn vị bằng chữ.
     Cấm "hoặc", "or", "khoảng", "~"... trong phần đơn vị  -> FAIL (bad_number_format)
  6. Nhiều dòng ANSWER thì mọi giá trị phải giống nhau    -> nếu không: FAIL (conflicting_answers)
  7. Giá trị == đáp án                              -> PASS, ngược lại FAIL (wrong_value)

Định dạng số chấp nhận: 15000, 15.000, 15,000, 15 000 (dấu phân cách nghìn đúng nhóm 3 chữ số).
"""
from __future__ import annotations

import re
from dataclasses import dataclass

VERIFIER_VERSION = "v3"
MAX_CHARS = 6000

_THINK_CLOSED = re.compile(r"<think>.*?</think>", re.S | re.I)
_THINK_OPEN = re.compile(r"<think>.*\Z", re.S | re.I)
_ANSWER_LINE = re.compile(r"^[ \t>*_`#-]*ANSWER[ \t]*[:：][ \t]*(.*?)[ \t*_`.]*$", re.M | re.I)
_NUMBER = r"-?[0-9]{1,3}(?:\.[0-9]{3})+|-?[0-9]{1,3}(?:,[0-9]{3})+|-?[0-9]{1,3}(?: [0-9]{3})+|-?[0-9]+"
_VALUE = re.compile(rf"({_NUMBER})(?:[ \t]*((?:[^\W\d_]|[ \t./])*))?")
_BLOCKED_UNIT = re.compile(r"\b(hoặc|hay|or|và|and|khoảng|xấp xỉ|tầm|chừng)\b|[~≈]", re.I)


@dataclass
class Verdict:
    passed: bool
    reason: str
    value: int | None = None


def clean_output(text: str | None) -> str:
    """Bỏ phần suy nghĩ <think> mà verifier không chấm."""
    if not text:
        return ""
    text = _THINK_CLOSED.sub("", text)
    return _THINK_OPEN.sub("", text).strip()


def parse_value(raw: str) -> int | None:
    m = _VALUE.fullmatch(raw.strip())
    if not m:
        return None
    unit = (m.group(2) or "").strip()
    if len(unit) > 20 or _BLOCKED_UNIT.search(unit):
        return None
    return int(re.sub(r"[., ]", "", m.group(1)))


def extract_answer(text: str | None) -> tuple[int | None, str]:
    """Trả về (giá trị, lý do). giá trị None nghĩa là không đọc được đáp án."""
    if text is None or not text.strip():
        return None, "empty_output"
    body = clean_output(text)
    if not body:
        return None, "empty_output"
    if len(body) > MAX_CHARS:
        return None, "too_long"
    raws = _ANSWER_LINE.findall(body)
    if not raws:
        return None, "no_answer_line"
    values = [parse_value(r) for r in raws]
    if any(v is None for v in values):
        return None, "bad_number_format"
    if len(set(values)) > 1:
        return None, "conflicting_answers"
    return values[0], "ok"


def verify(output: str | None, answer: int, error: str | None = None) -> Verdict:
    if error:
        return Verdict(False, "model_error")
    value, reason = extract_answer(output)
    if value is None:
        return Verdict(False, reason)
    if value != answer:
        return Verdict(False, "wrong_value", value)
    return Verdict(True, "ok", value)
