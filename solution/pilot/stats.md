# Số liệu (pilot/)

- Model: {'qwen2.5:1.5b': 40} · backend {'openai': 40} · temperature {'0.8': 40} · prompt {'p1': 40}
- Seed 100000–100009 · 10 task · lượt/task {4: 10}
- **40 lượt → 2 PASS (5.0%) → 1 giữ lại sau dedupe** (1 bản trùng bị bỏ)
- Lỗi gọi model (tính FAIL): 0
- Verdict thay đổi khi chấm lại bằng v3: 0

## Theo task

- Có ít nhất một PASS (dùng cho SFT): 1/10 (10.0%)
- Có cả PASS lẫn FAIL (tín hiệu DPO/RL): 1 (10.0%) → 1 cặp DPO
- Toàn PASS: 0 · toàn FAIL: 9

## Lý do bị loại

| Lý do | Số lượt | % trên tổng lượt |
|---|---|---|
| no_answer_line | 29 | 72.5% |
| wrong_value | 8 | 20.0% |
| bad_number_format | 1 | 2.5% |

## Theo độ khó

| | PASS / lượt | pass rate |
|---|---|---|
| 1 | 2/12 | 16.7% |
| 2 | 0/12 | 0.0% |
| 3 | 0/16 | 0.0% |

## Theo template

| | PASS / lượt | pass rate |
|---|---|---|
| chuyen_dong | 0/4 | 0.0% |
| giam_gia | 0/8 | 0.0% |
| hinh_chu_nhat | 2/12 | 16.7% |
| tien_thoi | 0/4 | 0.0% |
| tuoi | 0/12 | 0.0% |
