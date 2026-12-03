# Team

LAB 19 · Dataset từ environment của bạn. Nhóm 1–3 người · 105 phút trong buổi · nộp 12:45–13:00.

Hai phần: **environment** (task + verifier) và **dataset** (sinh → chấm → lọc). Nộp ba thứ: code, dataset, README một trang. Cách chấm: [RUBRIC.md](RUBRIC.md).

## Thông tin nhóm

- Tên nhóm (`TenNhom`, không dấu, không khoảng trắng): `Clove`
- Lớp: `L3A`
- Nơi nộp (repo, notebook hoặc thư mục; hình thức tự do, miễn người khác mở ra và hiểu được): thư mục [`solution/`](solution/) trong repo này, bắt đầu từ [`solution/README.md`](solution/README.md)
- Task nhóm chọn: toán đố tiếng Việt sinh theo seed (6 dạng × 3 mức khó), verifier đọc dòng `ANSWER: <số nguyên>` và so với đáp án do code tính

## Thành viên

Họ tên đầy đủ và MSSV của mọi thành viên. Nhóm một người chỉ điền dòng 1; nhóm hai người để trống dòng 3.

Vai do nhóm tự chia theo hai phần của lab:

- **Environment:** task, `reset` / action / `step`, chỗ model làm việc.
- **Verifier:** code trả PASS hoặc FAIL kèm lý do, và một ca đã thử lừa verifier (kết quả, và cách vá nếu lách được).
- **Dataset và README:** số lượt sinh, số giữ, vài mẫu bị loại kèm lý do, giới hạn còn thiếu.

| STT | Họ và tên | MSSV | Vai |
| --: | --------- | ---- | --- |
|   1 | Trần Tuấn Đăng | 2A202603618 | All: Environment, Verifier, Dataset và README |
|   2 |           |      |     |
|   3 |           |      |     |

## Cá nhân

Mỗi thành viên tự viết một mục bên dưới (chép mẫu, đổi tiêu đề thành họ tên không dấu và MSSV, ví dụ `## NguyenVanAn-20241234`).

## TranTuanDang-2A202603618

### Phần việc phụ trách

Làm một mình cả hai phần:

- Phần 1 (environment, verifier): [`env.py`](solution/env.py), [`verifier.py`](solution/verifier.py), [`tests.py`](solution/tests.py), [`redteam.py`](solution/redteam.py)
- Phần 2 (sinh, chấm, lọc): [`run.py`](solution/run.py), [`filter.py`](solution/filter.py), [`stats.py`](solution/stats.py), [`Makefile`](solution/Makefile), [`README.md`](solution/README.md)

### Đóng góp cụ thể

- **Task:** sinh toán đố tiếng Việt theo seed (tiền thối, tuổi, chuyển động, giảm giá, hình chữ nhật, tiết kiệm; 3 mức
  khó). Đáp án do solver tính từ tham số. Loại task không có nghiệm nguyên dương và task có đáp án trùng một số trong đề.
- **Verifier:** chỉ đọc dòng `ANSWER:`. Mỗi dòng đúng một số nguyên. Cấm `hoặc / khoảng / ~`. Nhiều dòng ANSWER phải
  cùng giá trị. Bỏ khối `<think>`. Output rỗng, quá 6000 ký tự hoặc lỗi gọi model → FAIL.
- **Thử lừa verifier:** 26 ca × 3 verifier. V1 "chứa đáp án" để lọt 13 ca, V2 "số cuối cùng" để lọt 9, V3 để lọt 1
  (đáp số đúng nhưng lập luận sai, đã ghi là giới hạn). Kiểu "liệt kê ±1" qua được V1 trên 1000/1000 task. Bỏ danh sách
  từ cấm thì `ANSWER: <đáp án> khoảng` lọt, nên danh sách được giữ lại. Trả lời hằng số `30` vẫn đúng 17/1000 task.
- **Dataset:** `qwen2.5:3b` qua Ollama. 200 lượt trên 50 task → 124 PASS (62.0%) → 124 mẫu giữ lại. Bị loại: 43 lượt
  sai đáp án, 30 lượt không có dòng ANSWER, 3 lượt sai định dạng số. 28 cặp DPO. Trước đó chạy 3 lần pilot; đổi prompt
  (nhắc định dạng sau đề) làm model 1.5B tăng từ 5% lên 37.5%.
- Có dùng AI coding assistant (Claude Code) hỗ trợ viết code. Verifier, red team và nhãn chấm tay do tác giả kiểm tra.

### Bằng chứng

- Tính lại số sinh / giữ / loại từ dữ liệu đã nộp (không cần model):
  `cd solution && python3 filter.py --raw data/raw.jsonl --out-dir data && python3 stats.py --dir data`
- Kiểm environment và verifier: `cd solution && python3 tests.py && python3 redteam.py`
- Dữ liệu: [`solution/data/`](solution/data/) (raw, kept, rejected, dpo_pairs, stats), mẫu bị loại:
  [`solution/data/rejected_examples.md`](solution/data/rejected_examples.md)
- Chấm tay verifier: [`solution/audit/audit_sheet.md`](solution/audit/audit_sheet.md) (50 nhãn), kết quả
  [`solution/audit/audit_result.md`](solution/audit/audit_result.md), tính lại bằng `cd solution && python3 audit.py score`.
  Kết quả: 20/20 mẫu được giữ đúng cả lập luận; 21/30 lượt `no_answer_line` có đáp số đúng (verifier loại oan).
- Mã commit: [`6c90016`](https://github.com/TunDangg/K5-L3A-Track3-DAY19-Clove-SyntheticDatasetLab/commit/6c90016) (bản nộp cuối; code, dataset và chấm tay nằm ở [`f424b30`](https://github.com/TunDangg/K5-L3A-Track3-DAY19-Clove-SyntheticDatasetLab/commit/f424b30))
