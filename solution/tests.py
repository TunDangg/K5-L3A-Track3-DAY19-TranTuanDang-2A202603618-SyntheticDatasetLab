"""Kiểm environment: chạy `python3 tests.py`. Không cần pytest."""
from collections import Counter

from env import MathWordEnv, TEMPLATES, generate_task, numbers_in, reference_solution
from verifier import verify

N = 3000


def test_deterministic():
    for s in range(300):
        assert generate_task(s).to_dict() == generate_task(s).to_dict(), s


def test_reference_passes_and_no_leak():
    for s in range(N):
        t = generate_task(s)
        assert t.answer > 0, s
        assert verify(reference_solution(t), t.answer).passed, s
        assert t.answer not in numbers_in(t.problem), s


def test_every_template_and_level():
    for name in TEMPLATES:
        for d in (1, 2, 3):
            for s in range(200):
                t = generate_task(s, difficulty=d, template=name)
                assert verify(reference_solution(t), t.answer).passed, (name, d, s)


def test_env_api():
    env = MathWordEnv()
    obs = env.reset(7)
    assert "ANSWER" in obs and env.task.problem in obs
    _, r, done, info = env.step(f"ANSWER: {env.task.answer}")
    assert r == 1.0 and done and info["reason"] == "ok"
    env.reset(7)
    _, r, _, info = env.step("ANSWER: 0")
    assert r == 0.0 and info["reason"] == "wrong_value"


def test_hand_checked():
    # Bài tính tay: 5×14.500 + 4×17.000 = 140.500; 200.000 − 140.500 = 59.500
    t = generate_task(0)
    assert (t.template, t.answer) == ("tien_thoi", 59_500), t


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"ok  {name}")
    tasks = [generate_task(s) for s in range(N)]
    print(f"\n{N} task, seed 0–{N - 1}")
    print("template :", dict(sorted(Counter(t.template for t in tasks).items())))
    print("difficulty:", dict(sorted(Counter(t.difficulty for t in tasks).items())))
    print("số đáp án khác nhau:", len({t.answer for t in tasks}))
