# LAB 19 · Toán đố tiếng Việt có verifier

## Làm gì

Environment sinh **toán đố tiếng Việt cấp tiểu học/THCS** theo seed (6 dạng: tiền thối, tuổi, chuyển động,
giảm giá, hình chữ nhật, tiết kiệm; 3 mức độ khó). Đáp án do code tính từ tham số, nên verifier chấm chính xác
mà không cần người đọc. Model nhỏ chạy local giải nhiều lần; giữ lời giải PASS, giữ cả mẫu FAIL kèm lý do.

| File | Vai trò |
|---|---|
| `env.py` | `reset(seed)` · action = nộp lời giải · `step()` · `verify()` · `reference_solution()` |
| `verifier.py` | Verifier v3: đọc đúng dòng `ANSWER: <số nguyên>` |
| `tests.py` | Cùng seed → cùng task; lời giải tham chiếu PASS trên 3000 seed; đáp án không nằm trong đề |
| `redteam.py` | 26 ca lách × 3 verifier + 5 chiến lược lười trên 1000 task → `redteam_report.md` |
| `run.py` | Gọi model (API kiểu OpenAI, mặc định Ollama) N task × k lượt → `data/raw.jsonl` |
| `filter.py` | Chấm lại bằng verifier hiện tại, dedupe → `kept / rejected / dpo_pairs.jsonl`, `rejected_examples.md` |
| `stats.py` | Mọi con số trong README → `data/stats.md`, `data/stats.json` |
| `audit.py` | Chấm tay: 20 mẫu giữ ngẫu nhiên + 30 lượt `no_answer_line` → `audit/audit_sheet.md`, kết quả `audit/audit_result.md` |

Chỉ cần Python 3.10+ chuẩn, không cần thư viện ngoài.
- Tính lại mọi số từ dữ liệu đã nộp (không cần model): `python3 filter.py --raw data/raw.jsonl --out-dir data && python3 stats.py --dir data`
- Sinh lại từ đầu (cần Ollama + `qwen2.5:3b`): `make all`. Output model có nhiễu từ temperature, nên số sẽ gần nhưng không trùng khít.

## Verifier kiểm gì

1. Bỏ khối `<think>…</think>`; output rỗng, lỗi gọi model, hoặc dài hơn 6000 ký tự → FAIL.
2. Phải có dòng bắt đầu bằng `ANSWER:`. Chỉ đọc đáp án ở đó, không lấy "số cuối cùng", không "chứa chuỗi".
3. Mỗi dòng ANSWER đúng **một** số nguyên (chấp nhận `15000`, `15.000`, `15,000`, kèm đơn vị bằng chữ).
   Cấm `hoặc / khoảng / ~` … Nhiều dòng ANSWER thì phải cùng giá trị.
4. So sánh bằng số nguyên với đáp án do solver tính.

Environment còn loại task hỏng (không có nghiệm nguyên dương) và task **lộ đáp án** (đáp án trùng một số trong đề).

## Đã thử lừa verifier thế nào

Chi tiết: [`redteam_report.md`](redteam_report.md). Trên 26 ca thử (task seed 0):

| Verifier | Output sai bị PASS | Output đúng bị FAIL |
|---|---|---|
| V1 "chứa đáp án" | 13 | 1 |
| V2 "số cuối cùng" | 9 | 0 |
| **V3 (dùng thật)** | 1 | 1 |

- V1 thua kiểu "liệt kê ±1": **1000/1000** task PASS. Dán đề kèm các số 0..999: 578/1000.
- V2 thua kiểu "sai đáp án rồi nhắc đáp án đúng ở cuối", prompt injection, `<think>` chưa đóng, chữ số fullwidth.
- V3 chặn được tất cả các ca trên. Thử bỏ danh sách từ cấm trong phần đơn vị thì `ANSWER: <đáp án> khoảng` lọt
  (chữ "khoảng" bị coi là đơn vị), nên danh sách này được giữ lại.
- Phát hiện: **luôn trả lời `30`** vẫn đúng **17/1000** task với cả V2 và V3, vì đáp án dạng tuổi/phút dồn về
  vài giá trị nhỏ. Đây là mức nền khi đọc pass rate.
- Hai giới hạn V3 không bắt được (ghi ở dưới): đáp số đúng nhưng lập luận sai; đúng nhưng không ghi dòng ANSWER.

Khi chạy model thật, verifier loại oan một số lời giải đúng. Ở pilot 3B, đọc tay 11 lượt `no_answer_line` thì
**9 lượt có đáp số đúng**: model ghi `Đáp án: X`, chỉ viết thành câu, hoặc ghi `ANSWER:` giữa dòng. Nhóm quyết
định **giữ verifier nguyên** và coi việc tuân thủ định dạng là một phần của task. Hệ quả: pass rate ở đây thấp
hơn tỉ lệ model thật sự giải đúng.

**Chấm tay trên dataset chính** ([`audit/audit_sheet.md`](audit/audit_sheet.md) → [`audit/audit_result.md`](audit/audit_result.md),
lấy mẫu bằng `python3 audit.py sample`, seed 0):

- **20 mẫu được giữ, lấy ngẫu nhiên trong 124:** 20/20 lời giải được chấm là đúng cả lập luận. Ba mẫu (A-08, A-19:
  chia làm tròn rồi ghi "≈"; A-12: làm tròn số tuần chưa chặt) vẫn được chấm đúng. Người chấm khắt khe hơn có thể
  đánh sai ba mẫu này.
- **Cả 30 lượt `no_answer_line`:** 21/30 có đáp số đúng, tức verifier loại oan. 9/30 đáp số sai hoặc bị cắt giữa chừng.
  Như vậy có 124 + 21 = **145/200 lượt (72.5%) có đáp số đúng**, so với pass rate 62.0% của verifier.

## Số liệu

Model `qwen2.5:3b` (3.1B, Q4_K_M) qua Ollama 0.40.19 trên MacBook M2 8GB, ngày 2026-12-03, temperature 0.8,
max_tokens 1024, request seed = `task_seed × 1000 + lượt`. Tất cả số dưới đây do `stats.py` in ra.

### Pilot: cùng 10 task × 4 lượt (seed 100000–100009, không trùng dataset chính)

| Cấu hình | PASS | Task có cả PASS lẫn FAIL | Task toàn FAIL | Lý do loại chính | Thư mục |
|---|---|---|---|---|---|
| qwen2.5:1.5b, prompt p1 | 2/40 (5.0%) | 1 | 9 | no_answer_line 29 | `pilot/` |
| qwen2.5:1.5b, prompt p2 | 15/40 (37.5%) | 6 | 3 | wrong_value 16 | `pilot_1.5b_p2/` |
| qwen2.5:3b, prompt p2 | 23/40 (57.5%) | 5 | 2 | no_answer_line 11 | `pilot_3b_p2/` |

- p1 đặt yêu cầu định dạng **trước** đề. Model 1.5B hay ghi `Đáp án: X` nên 29/40 lượt không có dòng ANSWER.
  p2 nhắc định dạng **sau** đề. Riêng việc đổi prompt đã tăng từ 5% lên 37.5% với cùng một model.
  Code hiện tại chỉ sinh prompt p2. Prompt p1 vẫn còn nguyên trong `pilot/raw.jsonl` (trường `prompt`) để kiểm.
- Chọn 3B + p2 vì pass rate nằm ở vùng giữa. Kế hoạch ban đầu là 100 task × 8 lượt, nhưng đã giảm xuống
  50 × 4 vì mỗi lượt mất 8–16 s trên máy, và máy nóng nên phải dừng giữa chừng hai lần.

### Dataset chính: `data/` (seed 0–49)

- **200 lượt trên 50 task (4 lượt/task) → 124 PASS (62.0%) → 124 mẫu giữ lại sau dedupe** (0 bản trùng).
- Lỗi gọi model: 0. Verdict đổi khi chấm lại bằng v3: 0.
- Task có ít nhất một PASS: 42/50. **Task có cả PASS lẫn FAIL: 28/50 → 28 cặp DPO.** Toàn PASS: 14. Toàn FAIL: 8.

| Lý do bị loại | Lượt |
|---|---|
| wrong_value | 43 |
| no_answer_line | 30 |
| bad_number_format | 3 (cả 3 đều là số thập phân sai: 30.66, 80.25, 60.07222) |

| Độ khó | PASS / lượt | | Template | PASS / lượt |
|---|---|---|---|---|
| 1 | 50/68 (73.5%) | | chuyen_dong | 21/48 (43.8%) |
| 2 | 47/60 (78.3%) | | giam_gia | 16/20 (80.0%) |
| 3 | 27/72 (37.5%) | | hinh_chu_nhat | 38/52 (73.1%) |
| | | | tien_thoi | 21/40 (52.5%) |
| | | | tiet_kiem | 22/32 (68.8%) |
| | | | tuoi | 6/8 (75.0%) |

Mẫu bị loại kèm lý do: [`data/rejected_examples.md`](data/rejected_examples.md). Số đầy đủ: [`data/stats.md`](data/stats.md).

## Còn thiếu gì

- **Chỉ chấm đáp số**, không chấm lập luận: lời giải sai mà đáp số đúng vẫn được giữ. Muốn dùng cho SFT cần
  kiểm thêm từng bước, hoặc lọc bằng model chấm.
- Mẫu đúng nhưng không ghi dòng `ANSWER:` bị loại (mất mẫu tốt): 21/30 lượt `no_answer_line` khi chấm tay.
- Chấm tay chỉ có một người và chỉ 20 mẫu được giữ, chưa đủ để ước lượng chắc tỉ lệ "đáp số đúng, lập luận sai".
- Đề sinh từ 6 template nên câu chữ lặp lại: đa dạng ngôn ngữ thấp, không đại diện cho toán đố thật.
  Chỉ có đáp án nguyên dương.
- Dedupe chỉ bắt bản trùng y hệt (sau chuẩn hoá khoảng trắng), chưa bắt bản gần trùng.
- Mọi lời giải đến từ một model nên mang lỗi và văn phong của model đó.

Có dùng AI coding assistant (Claude Code) để viết code; nhóm đã đọc và kiểm verifier bằng `tests.py` và `redteam.py`.
