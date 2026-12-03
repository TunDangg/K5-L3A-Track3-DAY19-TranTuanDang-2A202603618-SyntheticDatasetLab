# Số liệu (pilot_1.5b_p2/)

- Model: {'qwen2.5:1.5b': 40} · backend {'openai': 40} · temperature {'0.8': 40} · prompt {'p2': 40}
- Seed 100000–100009 · 10 task · lượt/task {4: 10}
- **40 lượt → 15 PASS (37.5%) → 15 giữ lại sau dedupe** (0 bản trùng bị bỏ)
- Lỗi gọi model (tính FAIL): 0
- Verdict thay đổi khi chấm lại bằng v3: 0

## Theo task

- Có ít nhất một PASS (dùng cho SFT): 7/10 (70.0%)
- Có cả PASS lẫn FAIL (tín hiệu DPO/RL): 6 (60.0%) → 6 cặp DPO
- Toàn PASS: 1 · toàn FAIL: 3

## Lý do bị loại

| Lý do | Số lượt | % trên tổng lượt |
|---|---|---|
| wrong_value | 16 | 40.0% |
| no_answer_line | 9 | 22.5% |

## Theo độ khó

| | PASS / lượt | pass rate |
|---|---|---|
| 1 | 6/12 | 50.0% |
| 2 | 8/12 | 66.7% |
| 3 | 1/16 | 6.2% |

## Theo template

| | PASS / lượt | pass rate |
|---|---|---|
| chuyen_dong | 0/4 | 0.0% |
| giam_gia | 5/8 | 62.5% |
| hinh_chu_nhat | 6/12 | 50.0% |
| tien_thoi | 1/4 | 25.0% |
| tuoi | 3/12 | 25.0% |
