# Số liệu (pilot_3b_p2/)

- Model: {'qwen2.5:3b': 40} · backend {'openai': 40} · temperature {'0.8': 40} · prompt {'p2': 40}
- Seed 100000–100009 · 10 task · lượt/task {4: 10}
- **40 lượt → 23 PASS (57.5%) → 23 giữ lại sau dedupe** (0 bản trùng bị bỏ)
- Lỗi gọi model (tính FAIL): 0
- Verdict thay đổi khi chấm lại bằng v3: 0

## Theo task

- Có ít nhất một PASS (dùng cho SFT): 8/10 (80.0%)
- Có cả PASS lẫn FAIL (tín hiệu DPO/RL): 5 (50.0%) → 5 cặp DPO
- Toàn PASS: 3 · toàn FAIL: 2

## Lý do bị loại

| Lý do | Số lượt | % trên tổng lượt |
|---|---|---|
| no_answer_line | 11 | 27.5% |
| wrong_value | 6 | 15.0% |

## Theo độ khó

| | PASS / lượt | pass rate |
|---|---|---|
| 1 | 8/12 | 66.7% |
| 2 | 9/12 | 75.0% |
| 3 | 6/16 | 37.5% |

## Theo template

| | PASS / lượt | pass rate |
|---|---|---|
| chuyen_dong | 0/4 | 0.0% |
| giam_gia | 7/8 | 87.5% |
| hinh_chu_nhat | 11/12 | 91.7% |
| tien_thoi | 2/4 | 50.0% |
| tuoi | 3/12 | 25.0% |
