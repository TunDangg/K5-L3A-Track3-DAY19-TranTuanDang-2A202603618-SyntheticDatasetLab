"""Cho model chạy N task × k lượt trong environment, ghi mọi lượt vào raw.jsonl.

Backend:
  openai : bất kỳ server nào có API /chat/completions kiểu OpenAI (Ollama, llama.cpp server,
           LM Studio, vLLM, free tier...). Mặc định trỏ tới Ollama ở localhost.
  mock   : model giả lập để test pipeline. KHÔNG dùng số liệu mock trong README.

Ví dụ:
  python3 run.py --model qwen2.5:1.5b --n-tasks 10 --k 4 --seed-start 100000 --out pilot/raw.jsonl
  python3 run.py --model qwen2.5:1.5b --n-tasks 100 --k 8 --out data/raw.jsonl

Chạy lại cùng lệnh sẽ bỏ qua các lượt đã có trong file (resume).
"""
from __future__ import annotations

import argparse
import json
import os
import random
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from env import PROMPT_VERSION, MathWordEnv, generate_task, numbers_in
from verifier import VERIFIER_VERSION


def call_openai(args, prompt: str, request_seed: int) -> tuple[str, str | None, dict]:
    content = prompt + (" /no_think" if args.no_think else "")
    body = {
        "model": args.model,
        "messages": [{"role": "user", "content": content}],
        "temperature": args.temperature,
        "max_tokens": args.max_tokens,
        "seed": request_seed,
        "stream": False,
    }
    req = urllib.request.Request(
        args.base_url.rstrip("/") + "/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {os.environ.get('OPENAI_API_KEY', 'none')}"},
    )
    with urllib.request.urlopen(req, timeout=args.timeout) as r:
        data = json.load(r)
    msg = data["choices"][0]["message"]
    reasoning = msg.get("reasoning") or msg.get("reasoning_content")
    return msg.get("content") or "", reasoning, data.get("usage") or {}


def call_mock(task, attempt: int) -> str:
    """Model giả: đúng với xác suất giảm theo độ khó, sai theo nhiều kiểu khác nhau."""
    rng = random.Random(f"{task.seed}-{attempt}")
    a = task.answer
    if rng.random() < {1: 0.8, 2: 0.5, 3: 0.25}[task.difficulty]:
        return rng.choice([f"Tính theo đề bài.\nANSWER: {a}",
                           f"Lời giải ngắn.\n**ANSWER: {a:,} {task.unit}**".replace(",", "."),
                           f"Ta có kết quả.\nANSWER: {a}"])
    return rng.choice([
        f"Tính nhầm một bước.\nANSWER: {a + rng.choice([-1, 1]) * rng.randint(1, 9) * (1000 if a > 10000 else 1)}",
        f"ANSWER: {rng.choice(sorted(numbers_in(task.problem)))}",
        f"Đáp số: {a}",
        f"ANSWER: {a - 1} hoặc {a}",
        "",
        "ANSWER: <số nguyên>",
    ])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--backend", choices=["openai", "mock"], default="openai")
    ap.add_argument("--model", default="qwen2.5:1.5b")
    ap.add_argument("--base-url", default="http://localhost:11434/v1")
    ap.add_argument("--n-tasks", type=int, default=100)
    ap.add_argument("--k", type=int, default=8, help="số lượt mỗi task")
    ap.add_argument("--seed-start", type=int, default=0)
    ap.add_argument("--difficulty", type=int, choices=[1, 2, 3], default=None, help="cố định độ khó")
    ap.add_argument("--template", default=None, help="cố định một template")
    ap.add_argument("--temperature", type=float, default=0.8)
    ap.add_argument("--max-tokens", type=int, default=1024)
    ap.add_argument("--timeout", type=float, default=180)
    ap.add_argument("--workers", type=int, default=1, help="số request song song")
    ap.add_argument("--no-think", action="store_true", help="thêm /no_think (cho Qwen3)")
    ap.add_argument("--retry-errors", action="store_true", help="chạy lại các lượt bị lỗi gọi model")
    ap.add_argument("--out", default="data/raw.jsonl")
    args = ap.parse_args()
    if args.backend == "mock":
        args.model = "mock-v1"

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if out.exists():
        lines = out.read_text(encoding="utf-8").splitlines()
        if args.retry_errors:  # bỏ các lượt lỗi khỏi file để chạy lại
            kept = [l for l in lines if json.loads(l)["error"] is None]
            print(f"--retry-errors: bỏ {len(lines) - len(kept)} lượt lỗi")
            out.write_text("".join(l + "\n" for l in kept), encoding="utf-8")
            lines = kept
        for line in lines:
            r = json.loads(line)
            done.add((r["task_id"], r["attempt"]))

    gen_args = {"difficulty": args.difficulty, "template": args.template}
    jobs = []
    for seed in range(args.seed_start, args.seed_start + args.n_tasks):
        task = generate_task(seed, **gen_args)
        jobs += [(seed, a) for a in range(args.k) if (task.id, a) not in done]
    print(f"{len(jobs)} lượt cần chạy ({len(done)} đã có) · model={args.model} · k={args.k} · T={args.temperature}")

    lock = threading.Lock()
    stats = {"n": 0, "pass": 0, "err": 0}
    t0 = time.time()

    def work(job):
        seed, attempt = job
        env = MathWordEnv(**gen_args)
        obs = env.reset(seed)
        task = env.task
        request_seed = seed * 1000 + attempt
        output, reasoning, usage, error = "", None, {}, None
        start = time.time()
        try:
            if args.backend == "mock":
                output = call_mock(task, attempt)
            else:
                output, reasoning, usage = call_openai(args, obs, request_seed)
        except (urllib.error.URLError, TimeoutError, OSError, KeyError, ValueError) as e:
            error = f"{type(e).__name__}: {e}"
        latency = time.time() - start
        env.output = output
        verdict = env.verify() if error is None else None
        rec = {
            "task_id": task.id, "seed": seed, "template": task.template, "difficulty": task.difficulty,
            "gen_args": gen_args, "answer": task.answer, "attempt": attempt,
            "backend": args.backend, "model": args.model, "temperature": args.temperature,
            "max_tokens": args.max_tokens, "request_seed": request_seed, "no_think": args.no_think,
            "prompt_version": PROMPT_VERSION, "prompt": obs, "output": output, "reasoning": reasoning, "error": error,
            "latency_s": round(latency, 3), "usage": usage,
            "verifier_version": VERIFIER_VERSION,
            "pass": bool(verdict and verdict.passed),
            "reason": verdict.reason if verdict else "model_error",
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        with lock:
            with out.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            stats["n"] += 1
            stats["pass"] += rec["pass"]
            stats["err"] += error is not None
            if stats["n"] % 10 == 0 or stats["n"] == len(jobs):
                el = time.time() - t0
                print(f"  {stats['n']}/{len(jobs)} · PASS {stats['pass']} · lỗi {stats['err']} · "
                      f"{el:.0f}s ({el / stats['n']:.1f}s/lượt)", flush=True)
            if error and stats["err"] <= 3:
                print(f"  ! {error}", file=sys.stderr, flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(work, jobs))
    print(f"xong -> {out}")


if __name__ == "__main__":
    main()
