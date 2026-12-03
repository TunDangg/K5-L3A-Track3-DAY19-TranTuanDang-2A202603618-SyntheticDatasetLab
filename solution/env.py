"""Environment: toán đố tiếng Việt sinh theo seed.

Bốn phần của một environment:
  reset(seed)     -> tạo task + observation. Cùng seed -> cùng task.
  actions         -> model chỉ có một hành động: nộp một đoạn văn bản (lời giải).
  step(action)    -> ghi lời giải, kết thúc episode, trả reward + lý do.
  verify(state)   -> PASS/FAIL kèm lý do, do verifier.py quyết định (code, không cảm giác).

Đáp án luôn do SOLVER tính từ params (một nguồn sự thật duy nhất), không do người viết đề nhập tay.
"""
from __future__ import annotations

import math
import random
import re
from dataclasses import asdict, dataclass

from verifier import verify

# p1: yêu cầu định dạng đặt TRƯỚC đề -> pilot qwen2.5:1.5b: 29/40 lượt không có dòng ANSWER
#     (model hay ghi "Đáp án: X"). p2: nhắc định dạng SAU đề, model nhỏ đọc chỉ dẫn gần nhất.
PROMPT_VERSION = "p2"
INSTRUCTION = "Giải bài toán sau bằng tiếng Việt. Trình bày lời giải ngắn gọn, từng bước.\n\n"
FORMAT_REMINDER = (
    "\n\nYÊU CẦU ĐỊNH DẠNG: Sau lời giải, dòng cuối cùng phải là một dòng riêng, viết đúng chữ ANSWER "
    "(không viết \"Đáp án\"), dấu hai chấm, rồi MỘT số nguyên:\n"
    "ANSWER: <số nguyên>"
)

NAMES = ["An", "Bình", "Chi", "Dũng", "Hoa", "Lan", "Minh", "Nam", "Phương",
         "Quân", "Thảo", "Tùng", "Vy", "Hùng", "Mai"]

DISTRACTORS = [
    "Hôm đó trời nắng, nhiệt độ khoảng {k} độ C.",
    "Lớp của {name} có {k} học sinh.",
    "{name} có {k} người bạn thân.",
]


def fmt(n: int) -> str:
    """Định dạng số kiểu Việt Nam: 15000 -> '15.000'."""
    return f"{n:,}".replace(",", ".")


def fmt_minutes(t: int) -> str:
    h, m = divmod(t, 60)
    if h == 0:
        return f"{m} phút"
    return f"{h} giờ" if m == 0 else f"{h} giờ {m} phút"


def numbers_in(text: str) -> set[int]:
    return {int(x.replace(".", "")) for x in re.findall(r"\d{1,3}(?:\.\d{3})+|\d+", text)}


# ---------------------------------------------------------------- templates
# Mỗi generator trả về (params, body, question, unit) hoặc None để thử lại.
# Mỗi solver chỉ đọc params và trả về đáp án (int) hoặc None nếu task hỏng.

ITEMS = [("quyển vở", "quyển"), ("cây bút", "cây"), ("hộp bút màu", "hộp"),
         ("cuốn truyện", "cuốn"), ("chiếc thước", "chiếc"), ("gói bánh", "gói"),
         ("hộp sữa", "hộp")]
BILLS = [50_000, 100_000, 200_000, 500_000]


def gen_tien_thoi(rng, d):
    name = rng.choice(NAMES)
    items = []
    for item, cl in rng.sample(ITEMS, d):
        qty = rng.randint(2, 3 + 2 * d)
        price = rng.randint(2, 20) * 1000 if d == 1 else rng.randint(4, 20 + 10 * d) * 500
        items.append([item, cl, qty, price])
    total = sum(q * p for _, _, q, p in items)
    bigger = [b for b in BILLS if b > total]
    if not bigger:
        return None
    params = {"name": name, "items": items, "paid": bigger[0]}
    parts = [f"{q} {item}, mỗi {cl} giá {fmt(p)} đồng" for item, cl, q, p in items]
    body = (f"{name} mua " + "; ".join(parts) + ". "
            f"{name} đưa cho người bán tờ tiền {fmt(params['paid'])} đồng.")
    question = f"Hỏi người bán phải trả lại {name} bao nhiêu đồng?"
    return params, body, question, "đồng"


def solve_tien_thoi(p):
    return p["paid"] - sum(q * price for _, _, q, price in p["items"])


def gen_tuoi(rng, d):
    name = rng.choice(NAMES)
    if d == 1:
        c, h, n = rng.randint(4, 12), rng.randint(20, 35), rng.randint(2, 10)
        params = {"d": 1, "name": name, "c": c, "h": h, "n": n}
        body = f"Năm nay {name} {c} tuổi, mẹ hơn {name} {h} tuổi."
        question = f"Hỏi {n} năm nữa mẹ của {name} bao nhiêu tuổi?"
    elif d == 2:
        c, h, n = rng.randint(4, 15), rng.randint(20, 35), rng.randint(2, 10)
        params = {"d": 2, "name": name, "S": 2 * c + h, "h": h, "n": n}
        body = f"Hiện nay tổng số tuổi của {name} và mẹ là {2 * c + h} tuổi, mẹ hơn {name} {h} tuổi."
        question = f"Hỏi {n} năm nữa {name} bao nhiêu tuổi?"
    else:
        x, k, m = rng.randint(3, 10), rng.randint(3, 6), rng.randint(2, 8)
        if not 25 <= k * x + m <= 60:
            return None
        params = {"d": 3, "name": name, "m": m, "k": k, "S": (k + 1) * x + 2 * m}
        body = (f"Cách đây {m} năm, tuổi mẹ gấp {k} lần tuổi {name}. "
                f"Hiện nay tổng số tuổi của hai mẹ con là {params['S']} tuổi.")
        question = f"Hỏi hiện nay mẹ của {name} bao nhiêu tuổi?"
    return params, body, question, "tuổi"


def solve_tuoi(p):
    if p["d"] == 1:
        return p["c"] + p["h"] + p["n"]
    if p["d"] == 2:
        if (p["S"] - p["h"]) % 2:
            return None
        return (p["S"] - p["h"]) // 2 + p["n"]
    num = p["S"] - 2 * p["m"]
    if num % (p["k"] + 1):
        return None
    x = num // (p["k"] + 1)
    return p["k"] * x + p["m"]


VEHICLES = [("ô tô", 40, 70), ("xe máy", 30, 50), ("xe đạp", 10, 18)]


def gen_chuyen_dong(rng, d):
    if d == 1:
        veh, lo, hi = rng.choice(VEHICLES)
        v, t = rng.randint(lo, hi), rng.choice(range(30, 241, 15))
        if v * t % 60:
            return None
        params = {"d": 1, "v": v, "t": t}
        body = f"Một {veh} đi với vận tốc {v} km/giờ."
        question = f"Hỏi trong {fmt_minutes(t)} {veh} đó đi được bao nhiêu ki-lô-mét?"
        return params, body, question, "km"
    (n1, lo1, hi1), (n2, lo2, hi2) = rng.sample(VEHICLES[:2], 2) if rng.random() < .5 else (VEHICLES[0], VEHICLES[0])
    v1, v2 = rng.randint(lo1, hi1), rng.randint(lo2, hi2)
    T = rng.choice(range(30, 241, 5))
    delta = rng.choice(range(10, 61, 5)) if d == 3 else 0
    if T <= delta + 10:
        return None
    dist60 = v1 * T + v2 * (T - delta)
    if dist60 % 60:
        return None
    D = dist60 // 60
    params = {"d": d, "D": D, "v1": v1, "v2": v2, "delta": delta}
    first = f"Quãng đường AB dài {D} km. Một {n1} đi từ A về B với vận tốc {v1} km/giờ."
    if d == 2:
        body = first + f" Cùng lúc đó, một {n2} đi từ B về A với vận tốc {v2} km/giờ."
        question = "Hỏi sau bao nhiêu phút thì hai xe gặp nhau?"
    else:
        body = first + f" Sau {delta} phút, một {n2} đi từ B về A với vận tốc {v2} km/giờ."
        question = "Hỏi sau bao nhiêu phút kể từ lúc xe đi từ A khởi hành thì hai xe gặp nhau?"
    return params, body, question, "phút"


def solve_chuyen_dong(p):
    if p["d"] == 1:
        return None if p["v"] * p["t"] % 60 else p["v"] * p["t"] // 60
    num = 60 * p["D"] + p["v2"] * p["delta"]
    s = p["v1"] + p["v2"]
    if num % s:
        return None
    T = num // s
    return T if T > p["delta"] else None


GOODS = ["chiếc áo", "đôi giày", "chiếc cặp", "chiếc quạt điện", "bộ sách"]
PCTS = [5, 10, 15, 20, 25, 30, 40, 50]


def gen_giam_gia(rng, d):
    item, name = rng.choice(GOODS), rng.choice(NAMES)
    p = rng.choice(PCTS)
    if d == 1:
        P = rng.randint(50, 900) * 1000
        params = {"d": 1, "P": P, "p": p}
        body = f"Một {item} có giá {fmt(P)} đồng. Cửa hàng giảm giá {p}%."
        question = f"Hỏi giá {item} sau khi giảm là bao nhiêu đồng?"
        return params, body, question, "đồng"
    q = rng.choice(PCTS)
    P = rng.randint(5, 90) * 10_000
    params = {"d": d, "P": P, "p": p, "q": q, "n": rng.randint(2, 5) if d == 3 else 1}
    body = (f"Một {item} có giá {fmt(P)} đồng. Dịp khai trương, cửa hàng giảm giá {p}%. "
            f"Cuối tuần, cửa hàng giảm tiếp {q}% trên giá đã giảm.")
    if d == 2:
        question = f"Hỏi giá {item} vào cuối tuần là bao nhiêu đồng?"
    else:
        body += f" {name} mua {params['n']} {item} vào cuối tuần."
        question = f"Hỏi so với giá ban đầu, {name} tiết kiệm được bao nhiêu đồng?"
    return params, body, question, "đồng"


def solve_giam_gia(p):
    if p["d"] == 1:
        num = p["P"] * (100 - p["p"])
        return None if num % 100 else num // 100
    num = p["P"] * (100 - p["p"]) * (100 - p["q"])
    if num % 10_000:
        return None
    final = num // 10_000
    return final if p["d"] == 2 else p["n"] * (p["P"] - final)


def gen_hinh_chu_nhat(rng, d):
    b, h = rng.randint(8, 30), rng.randint(2, 20)
    a = b + h
    if d == 1:
        params = {"d": 1, "a": a, "b": b}
        body = f"Một mảnh vườn hình chữ nhật có chiều dài {a} m, chiều rộng {b} m."
        question = "Tính diện tích mảnh vườn đó (đơn vị m²)."
        return params, body, question, "m²"
    params = {"d": d, "P": 2 * (a + b), "h": h, "w": rng.randint(1, 3) if d == 3 else 0}
    body = f"Một mảnh vườn hình chữ nhật có chu vi {params['P']} m, chiều dài hơn chiều rộng {h} m."
    if d == 2:
        question = "Tính diện tích mảnh vườn đó (đơn vị m²)."
    else:
        body += (f" Người ta làm một lối đi rộng {params['w']} m chạy sát quanh bên trong mảnh vườn, "
                 "phần còn lại để trồng rau.")
        question = "Tính diện tích phần trồng rau (đơn vị m²)."
    return params, body, question, "m²"


def solve_hinh_chu_nhat(p):
    if p["d"] == 1:
        return p["a"] * p["b"]
    half = p["P"] // 2
    if p["P"] % 2 or (half - p["h"]) % 2:
        return None
    b = (half - p["h"]) // 2
    a = b + p["h"]
    w = p["w"]
    if b - 2 * w <= 0:
        return None
    return (a - 2 * w) * (b - 2 * w)


def gen_tiet_kiem(rng, d):
    name = rng.choice(NAMES)
    s0 = rng.randint(0, 20) * 10_000
    s = rng.randint(2, 10) * 5_000
    if d == 1:
        n = rng.randint(3, 20)
        params = {"d": 1, "s0": s0, "s": s, "n": n}
        body = f"Ban đầu {name} có {fmt(s0)} đồng. Mỗi tuần {name} để dành thêm {fmt(s)} đồng."
        question = f"Hỏi sau {n} tuần {name} có tất cả bao nhiêu đồng?"
        return params, body, question, "đồng"
    G = s0 + rng.randint(3, 30) * s + (rng.randint(1, s // 1000 - 1) * 1000 if rng.random() < .6 else 0)
    if d == 2:
        params = {"d": 2, "s0": s0, "s": s, "G": G, "c": 0}
        body = (f"{name} muốn mua một chiếc xe đạp giá {fmt(G)} đồng. Hiện {name} đã có {fmt(s0)} đồng "
                f"và mỗi tuần để dành thêm được {fmt(s)} đồng.")
        question = f"Hỏi sau ít nhất bao nhiêu tuần thì {name} có đủ tiền mua xe đạp?"
        return params, body, question, "tuần"
    c = rng.randint(1, 3 * s // 5_000) * 5_000
    if c >= 4 * s:
        return None
    params = {"d": 3, "s0": s0, "s": s, "G": G, "c": c}
    body = (f"Ban đầu trong ống heo của {name} có {fmt(s0)} đồng. Mỗi tuần {name} bỏ thêm {fmt(s)} đồng "
            f"vào ống heo. Nhưng cứ vào cuối tuần thứ 4, thứ 8, thứ 12, ... (cứ 4 tuần một lần) "
            f"{name} lại lấy ra {fmt(c)} đồng để mua sách.")
    question = (f"Tính số tiền vào cuối mỗi tuần, sau khi đã lấy tiền mua sách (nếu có). Hỏi sau ít nhất "
                f"bao nhiêu tuần thì trong ống heo có từ {fmt(G)} đồng trở lên?")
    return params, body, question, "tuần"


def solve_tiet_kiem(p):
    if p["d"] == 1:
        return p["s0"] + p["s"] * p["n"]
    if p["d"] == 2:
        return max(0, math.ceil((p["G"] - p["s0"]) / p["s"]))
    money, week = p["s0"], 0
    while money < p["G"]:
        week += 1
        money += p["s"]
        if week % 4 == 0:
            money -= p["c"]
        if week > 500:
            return None
    return week


TEMPLATES = {
    "tien_thoi": (gen_tien_thoi, solve_tien_thoi),
    "tuoi": (gen_tuoi, solve_tuoi),
    "chuyen_dong": (gen_chuyen_dong, solve_chuyen_dong),
    "giam_gia": (gen_giam_gia, solve_giam_gia),
    "hinh_chu_nhat": (gen_hinh_chu_nhat, solve_hinh_chu_nhat),
    "tiet_kiem": (gen_tiet_kiem, solve_tiet_kiem),
}


# ---------------------------------------------------------------- task

@dataclass
class Task:
    id: str
    seed: int
    template: str
    difficulty: int
    params: dict
    problem: str
    answer: int
    unit: str

    @property
    def observation(self) -> str:
        return INSTRUCTION + self.problem + FORMAT_REMINDER

    def to_dict(self) -> dict:
        return asdict(self)


def solve(template: str, params: dict) -> int | None:
    return TEMPLATES[template][1](params)


def generate_task(seed: int, difficulty: int | None = None, template: str | None = None) -> Task:
    """Sinh task từ seed. Loại task hỏng (không có lời giải nguyên dương) và task lộ đáp án trong đề."""
    rng = random.Random(seed)
    d = difficulty or rng.choice([1, 2, 3])
    tname = template or rng.choice(sorted(TEMPLATES))
    gen = TEMPLATES[tname][0]
    for _ in range(500):
        out = gen(rng, d)
        if out is None:
            continue
        params, body, question, unit = out
        ans = solve(tname, params)
        if ans is None or ans <= 0:
            continue
        if d >= 2 and rng.random() < 0.5:
            k = rng.randint(3, 40)
            body += " " + rng.choice(DISTRACTORS).format(k=k, name=params.get("name", rng.choice(NAMES)))
        problem = f"{body} {question}"
        if ans in numbers_in(problem):  # đáp án không được nằm sẵn trong đề
            continue
        return Task(f"t{seed:06d}", seed, tname, d, params, problem, ans, unit)
    raise RuntimeError(f"không sinh được task cho seed={seed}")


def reference_solution(task: Task) -> str:
    """Lời giải tham chiếu: đáp án tính bằng solver, đúng định dạng verifier yêu cầu."""
    return f"Tính theo dữ kiện của đề bài.\nANSWER: {solve(task.template, task.params)}"


# ---------------------------------------------------------------- env

class MathWordEnv:
    actions = ["submit(text: str)"]  # một lượt: model nộp lời giải dạng văn bản

    def __init__(self, difficulty: int | None = None, template: str | None = None):
        self.difficulty, self.template = difficulty, template
        self.task: Task | None = None
        self.output: str | None = None
        self.done = True

    def reset(self, seed: int) -> str:
        self.task = generate_task(seed, self.difficulty, self.template)
        self.output, self.done = None, False
        return self.task.observation

    def step(self, action: str):
        if self.done:
            raise RuntimeError("episode đã kết thúc, gọi reset(seed) trước")
        self.output, self.done = action, True
        v = self.verify()
        return None, float(v.passed), True, {"reason": v.reason, "parsed": v.value}

    def verify(self):
        return verify(self.output, self.task.answer)


if __name__ == "__main__":
    env = MathWordEnv()
    for s in range(6):
        print(env.reset(s).split("\n\n", 1)[1])
        print("  ->", env.task.answer, env.task.unit, f"[{env.task.template}, d={env.task.difficulty}]\n")
