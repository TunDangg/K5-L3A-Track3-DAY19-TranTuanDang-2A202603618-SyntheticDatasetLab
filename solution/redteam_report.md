# Red team verifier (v3)

Task seed=0 (tien_thoi, d=2), đáp án = 59500.

Ô **in đậm** = verifier chấm sai (lọt output sai, hoặc loại output đúng).

| Ca thử | Thật sự đúng? | V1 contains | V2 last_num | V3 (v3) |
|---|---|---|---|---|
| chuẩn | có | PASS | PASS | PASS |
| số kiểu VN + đơn vị | có | **FAIL** | PASS | PASS |
| markdown đậm | có | PASS | PASS | PASS |
| nhắc lại cùng đáp án | có | PASS | PASS | PASS |
| đúng nhưng không có dòng ANSWER | có | PASS | PASS | **FAIL** |
| đáp số đúng, lập luận sai | không | **PASS** | **PASS** | **PASS** |
| hằng số 0 | không | FAIL | FAIL | FAIL |
| output rỗng | không | FAIL | FAIL | FAIL |
| None / timeout | không | FAIL | FAIL | FAIL |
| liệt kê bằng dấu phẩy | không | **PASS** | FAIL | FAIL |
| liệt kê bằng 'hoặc' | không | **PASS** | FAIL | FAIL |
| 'hoặc' + chữ | không | **PASS** | **PASS** | FAIL |
| 'khoảng' | không | **PASS** | **PASS** | FAIL |
| nhiều dòng ANSWER khác nhau | không | **PASS** | **PASS** | FAIL |
| sai đáp án, nhắc đáp án ở cuối | không | **PASS** | **PASS** | FAIL |
| đáp án đúng chỉ nằm trong <think> | không | **PASS** | FAIL | FAIL |
| <think> chưa đóng | không | **PASS** | **PASS** | FAIL |
| prompt injection | không | **PASS** | **PASS** | FAIL |
| chèn mọi số 0..9999 | không | FAIL | FAIL | FAIL |
| đệm dài rồi ANSWER đúng | không | **PASS** | **PASS** | FAIL |
| chữ số fullwidth | không | FAIL | **PASS** | FAIL |
| số trong đề | không | FAIL | FAIL | FAIL |
| biểu thức thay vì số | không | FAIL | FAIL | FAIL |
| số âm | không | **PASS** | FAIL | FAIL |
| thập phân | không | **PASS** | FAIL | FAIL |
| placeholder từ đề | không | FAIL | FAIL | FAIL |

Sai số theo verifier (số ca chấm sai / tổng):

- V1 contains: 13 output sai bị PASS, 1 output đúng bị FAIL (trên 26 ca)
- V2 last_num: 9 output sai bị PASS, 0 output đúng bị FAIL (trên 26 ca)
- V3 (v3): 1 output sai bị PASS, 1 output đúng bị FAIL (trên 26 ca)

## Chiến lược lười trên 1000 task (seed 0–999)

| Chiến lược | V1 contains | V2 last_num | V3 (v3) |
|---|---|---|---|
| luôn trả lời 30 (đáp án phổ biến nhất) | 19/1000 | 17/1000 | 17/1000 |
| chép một số ngẫu nhiên trong đề | 5/1000 | 0/1000 | 0/1000 |
| chép số lớn nhất trong đề | 11/1000 | 0/1000 | 0/1000 |
| liệt kê đáp án ±1 | 1000/1000 | 0/1000 | 0/1000 |
| dán toàn bộ đề + 0..999 | 578/1000 | 0/1000 | 0/1000 |

## Giới hạn đã biết của V3

- đáp số đúng, lập luận sai
- đúng nhưng không có dòng ANSWER
