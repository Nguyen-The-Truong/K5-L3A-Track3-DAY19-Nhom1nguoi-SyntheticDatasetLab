# Team

LAB 19 · Dataset từ environment của bạn. Nhóm 1–3 người · 105 phút trong buổi · nộp 12:45–13:00.

Hai phần: **environment** (task + verifier) và **dataset** (sinh → chấm → lọc). Nộp ba thứ: code, dataset, README một trang. Cách chấm: [RUBRIC.md](RUBRIC.md).

## Thông tin nhóm

- Tên nhóm (`TenNhom`, không dấu, không khoảng trắng):
- Lớp: `L3A`
- Nơi nộp (repo, notebook hoặc thư mục; hình thức tự do, miễn người khác mở ra và hiểu được): https://github.com/Nguyen-The-Truong/K5-L3A-Track3-DAY19-Nhom1nguoi-SyntheticDatasetLab (code và README trong `solution/`, dataset trong `dataset/`)
- Task nhóm chọn: viết hàm Python từ mô tả (24 bài nhỏ); verifier chạy test ẩn trong subprocess, model `qwen2.5:3b` chạy local

## Thành viên

Họ tên đầy đủ và MSSV của mọi thành viên. Nhóm một người chỉ điền dòng 1; nhóm hai người để trống dòng 3.

Vai do nhóm tự chia theo hai phần của lab:

- **Environment:** task, `reset` / action / `step`, chỗ model làm việc.
- **Verifier:** code trả PASS hoặc FAIL kèm lý do, và một ca đã thử lừa verifier (kết quả, và cách vá nếu lách được).
- **Dataset và README:** số lượt sinh, số giữ, vài mẫu bị loại kèm lý do, giới hạn còn thiếu.

| STT | Họ và tên | MSSV | Vai |
| --: | --------- | ---- | --- |
|   1 | <điền họ tên> | <điền MSSV> | Environment, verifier, dataset và README (làm một mình) |
|   2 |           |      |     |
|   3 |           |      |     |

## Cá nhân

Mỗi thành viên tự viết một mục bên dưới (chép mẫu, đổi tiêu đề thành họ tên không dấu và MSSV, ví dụ `## NguyenVanAn-20241234`).

## <HoVaTen-MSSV: đổi tiêu đề này thành họ tên không dấu và MSSV>

### Phần việc phụ trách

Cả hai phần (làm một mình). Phần 1: `solution/tasks.py`, `solution/verifier.py`, `solution/exploits.py`, `solution/check_verifier.py`. Phần 2: `solution/gen.py`, `solution/build.py`, `dataset/`.

### Đóng góp cụ thể

- Task: 24 bài viết hàm Python từ mô tả. Verifier PASS khi mọi test ẩn (3–7 test mỗi bài) cho đúng kết quả và đúng kiểu; đáp án mong đợi không vào tiến trình chạy code, kết quả trả về qua kênh JSON có nonce, nên so sánh do tiến trình cha làm.
- Ca đã thử lừa: 8 kiểu (`sys.exit(0)`, `os._exit(0)`, object có `__eq__` luôn True, in "ALL TESTS PASSED", hardcode ví dụ, in kết quả giả, vòng lặp vô hạn, `return None`). Một verifier yếu (tin exit code 0) bị lừa 24/24 bởi ba kiểu đầu; verifier cứng chặn cả 8 kiểu (0/24). Chi tiết trong `solution/README.md`.
- Dataset: sinh 192 lượt (24 task x 8), qua verifier 146, bỏ 51 mẫu trùng code, giữ 95; 97 mẫu bị loại (46 FAIL và 51 trùng) kèm lý do trong `dataset/rejected.jsonl`.
- Dùng AI coding assistant: code, dataset và README được viết với sự hỗ trợ của Claude Code (Anthropic); các số liệu do script đếm từ dữ liệu thật. Cũng ghi trong `solution/README.md`.

### Bằng chứng

- Repo: xem commit `02eb4d8` trên nhánh `main`.
- Tính lại: `cd solution`, rồi `python check_verifier.py` (exploit), `python gen.py` (cần Ollama và `qwen2.5:3b`), `python build.py` (ghi `results/stats.json` và `dataset/`). Số sinh, số giữ, số loại nằm trong `solution/results/stats.json`.
- Chưa chạy: chỉ 1 model, 1 lần chạy; verifier chưa phải sandbox thật (xem mục giới hạn trong `solution/README.md`).
