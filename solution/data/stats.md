# Số liệu (data/)

- Model: {'qwen2.5:3b': 200} · backend {'openai': 200} · temperature {'0.8': 200} · prompt {'p2': 200}
- Seed 0–49 · 50 task · lượt/task {4: 50}
- **200 lượt → 124 PASS (62.0%) → 124 giữ lại sau dedupe** (0 bản trùng bị bỏ)
- Lỗi gọi model (tính FAIL): 0
- Verdict thay đổi khi chấm lại bằng v3: 0

## Theo task

- Có ít nhất một PASS (dùng cho SFT): 42/50 (84.0%)
- Có cả PASS lẫn FAIL (tín hiệu DPO/RL): 28 (56.0%) → 28 cặp DPO
- Toàn PASS: 14 · toàn FAIL: 8

## Lý do bị loại

| Lý do | Số lượt | % trên tổng lượt |
|---|---|---|
| wrong_value | 43 | 21.5% |
| no_answer_line | 30 | 15.0% |
| bad_number_format | 3 | 1.5% |

## Theo độ khó

| | PASS / lượt | pass rate |
|---|---|---|
| 1 | 50/68 | 73.5% |
| 2 | 47/60 | 78.3% |
| 3 | 27/72 | 37.5% |

## Theo template

| | PASS / lượt | pass rate |
|---|---|---|
| chuyen_dong | 21/48 | 43.8% |
| giam_gia | 16/20 | 80.0% |
| hinh_chu_nhat | 38/52 | 73.1% |
| tien_thoi | 21/40 | 52.5% |
| tiet_kiem | 22/32 | 68.8% |
| tuoi | 6/8 | 75.0% |
