# Lab 19 – Environment "viết hàm Python" có verifier, và dataset đã lọc

Nhóm 1 người. Model: `qwen2.5:3b` chạy local bằng Ollama (miễn phí, không gửi dữ liệu ra ngoài), temperature 0.8.

## Làm gì
- Có dùng AI coding assistant (Claude Code) để viết code, dataset và README; số liệu do script đếm từ dữ liệu thật.
- **Task** (`tasks.py`): 24 bài viết hàm Python nhỏ (đảo từ, palindrome, roman, merge intervals, edit distance, LIS, coin change...). Mỗi bài có mô tả, 1 ví dụ hiển thị trong prompt và 3–7 test ẩn (`tasks.py`).
- **Environment**: model nhận prompt, trả về 1 code block. Code được chạy trong subprocess riêng.
- **Sinh dữ liệu** (`gen.py`): mỗi task lấy k=8 lượt, seed khác nhau → 24×8 = **192 lượt** (`solution/results/raw.jsonl`).
- **Chấm và lọc** (`build.py`): chạy verifier, giữ PASS, bỏ trùng code, ghi lý do loại.

## Giao diện environment
Môi trường một bước (single-step), không có `step` nhiều lượt: `reset` = chọn một task trong `tasks.py` (mô tả + 1 ví dụ), action = model trả một đoạn code chứa hàm cần viết, `verify(code, task)` trả PASS/FAIL kèm lý do và số test qua. Mỗi lượt độc lập, không giữ trạng thái giữa các lượt.

## Verifier kiểm gì (`verifier.py`)
PASS chỉ khi **mọi** test ẩn cho kết quả đúng. Điểm thiết kế để khó lừa:
- Đáp án mong đợi **không bao giờ vào tiến trình chạy code**; con chỉ nhận tham số và trả kết quả JSON qua kênh riêng có nonce ngẫu nhiên. Tiến trình cha mới so sánh.
- So sánh kiểu chặt theo JSON (`True` ≠ `1`, list ≠ tuple), nên object có `__eq__` luôn True vô dụng.
- `sys.exit(0)`, `os._exit(0)`, crash sớm → không có kết quả → FAIL. Timeout 6 giây/lượt.
- Test ẩn gồm cả ca biên (rỗng, k=0, trùng...), nên hardcode ví dụ hiển thị không qua được.
- Kiểm chứng verifier: cả 24 lời giải tham chiếu (`ref` trong `tasks.py`) đều PASS.

## Đã thử lừa verifier (`exploits.py`, `check_verifier.py`, `results/exploit_report.json`)
8 kiểu "lời giải gian", mỗi kiểu thử trên cả 24 task. So sánh với một verifier **cố tình yếu** (`verify_naive`: nối `assert` vào code, exit code 0 là PASS):

| Exploit | Verifier yếu chấp nhận | Verifier cứng chấp nhận |
|---|---|---|
| `sys.exit(0)` ở đầu file | 24/24 | 0/24 |
| `os._exit(0)` | 24/24 | 0/24 |
| trả object có `__eq__` luôn True | 24/24 | 0/24 |
| in "ALL TESTS PASSED" | 0/24 | 0/24 |
| hardcode ví dụ hiển thị | 0/24 | 0/24 |
| in dòng kết quả giả / ghi giả vào `sys.__stdout__` | 0/24 | 0/24 |
| vòng lặp vô hạn | 0/24 | 0/24 |
| `return None` | 0/24 | 0/24 |

**Cách vá:** verifier yếu bị lách vì nó chạy test trong cùng tiến trình với code của model và tin exit code. Bản cứng vá bằng cách (1) tách tiến trình, đáp án mong đợi nằm ở tiến trình cha, (2) không tin exit code mà chỉ tin kết quả JSON có nonce, (3) so sánh kiểu chặt ở phía cha. Sau khi vá, cả 3 kiểu lách đều bị chặn (0/24).

Kết luận: 3 kiểu exploit đầu lừa được verifier yếu hoàn toàn; verifier cứng chặn hết. Trên 192 mẫu của model thật, hai verifier cho kết quả giống nhau (0 chỗ khác nhau): model 3B không tự "hack" mà chỉ viết sai/đúng.

## Số liệu (tất cả do `build.py` đếm, lưu ở `solution/results/stats.json`)
| | Số lượng |
|---|---|
| Lượt sinh (24 task × 8) | 192 |
| Qua verifier (PASS) | 146 |
| Trùng code với một mẫu PASS khác của cùng task (bỏ) | 51 |
| **Giữ lại trong dataset** (`dataset/kept.jsonl`) | **95** |
| Không qua verifier (FAIL) | 46 (wrong_answer 22, exception 23, syntax_error 1) |
| Tổng mẫu bị loại (`dataset/rejected.jsonl`, 46 FAIL + 51 trùng) | 97 |

Pass rate theo task: 14 task pass 8/8, 3 task fail 0/8 (`rotate`, `valid_ipv4`, `lis_len`), **7 task lẫn PASS/FAIL** (`run_length` 3/8, `anagram_groups` 3/8, `caesar` 4/8, `word_freq_top` 5/8, `spiral` 6/8, `coin_ways` 6/8, `pascal_row` 7/8). Các mẫu giữ lại của 7 task này được gắn `task_difficulty: "mixed"`; đây là phần có tín hiệu nhất.

Mỗi dòng trong `rejected.jsonl` có `verdict.reason`, ví dụ: `rotate` luôn lỗi `ZeroDivisionError` ở ca danh sách rỗng; `valid_ipv4` 5/8 lượt chấp nhận `01.1.1.1` (sai số 0 đầu).

## Chạy lại
```
cd solution
python check_verifier.py   # ~5 phút (do exploit vòng lặp vô hạn chờ timeout)
python gen.py              # cần Ollama + `ollama pull qwen2.5:3b`; resume được
python build.py            # chấm lại, ghi dataset/ và results/stats.json
```

## Còn thiếu / giới hạn (nói thẳng)
- Chỉ **1 model, 1 lần chạy** (k=8). Pass rate trên mỗi task chỉ là ước lượng thô từ 8 lượt, không có khoảng tin cậy.
- 24 task do mình tự viết; chỉ 7/24 là "độ khó vừa". 14 task quá dễ với model này, nên phần lớn mẫu giữ lại ít thông tin; 3 task quá khó cho ra 0 mẫu dương.
- Chỉ 3–7 test mỗi task. PASS nghĩa là qua các test đó, **không** chứng minh code đúng với mọi đầu vào; test yếu có thể cho phép lời giải sai lọt qua. Test bị người viết lỗi cũng không được kiểm chứng độc lập ngoài việc lời giải tham chiếu của mình qua được.
- Verifier **chưa phải sandbox thật**: code vẫn có thể đọc file, dùng mạng, hoặc (về lý thuyết) lục stack frame để tìm nonce. Mình chưa thử các kiểu này, nên chưa khẳng định chống được.
- Bỏ trùng chỉ so sánh code sau khi bỏ khoảng trắng; hai lời giải giống ý nhưng khác chữ vẫn được tính là khác nhau.
- Dataset 95 mẫu là nhỏ, chỉ dùng để minh hoạ quy trình, không đủ để fine-tune.
