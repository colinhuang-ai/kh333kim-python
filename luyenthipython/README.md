# PyQuest: Luyện thi Python

Ứng dụng web luyện thi Python theo phong cách Duolingo, viết bằng **Flask** và **SQLite**.

## Chạy ứng dụng

```bash
cd luyenthipython
pip install -r requirements.txt
python app.py            # hoặc: flask --app app run --debug
```

Mở http://127.0.0.1:5000 rồi đăng ký tài khoản. Lần chạy đầu, database `instance/pyquest.db` được tạo tự động, kèm toàn bộ câu hỏi.

## Tính năng

| Mục | Mô tả |
|---|---|
| **Học** | Lộ trình 9 chương, 18 bài, khoảng 110 câu. Mở khóa lần lượt từng bài; mỗi chương có phần *Hướng dẫn* tóm tắt kiến thức. |
| **Dạng câu hỏi** | Trắc nghiệm (phím 1–4), điền vào chỗ trống, sắp xếp mảnh code (word bank). |
| **Tim ❤️** | 5 tim, mỗi câu sai mất 1 tim, tự hồi 1 tim mỗi 20 phút. Hết tim thì không vào được bài mới. |
| **Luyện tập** | Ôn lại các câu từng làm sai (gồm cả câu sai trong đề thi). Không mất tim; mỗi lượt được +1 tim. |
| **Thi thử** | Tự import đề từ `../de_luyen_tap`, `../de_nang_cao`, `../de_data1002`. Có tính giờ, bảng câu hỏi, đánh dấu câu, xem lại kèm giải thích; có thêm chế độ *Đề ngẫu nhiên*. |
| **Động lực** | XP, chuỗi ngày (streak), mục tiêu XP hằng ngày, bảng xếp hạng tuần, thành tích. |
| **Giao diện** | Responsive (mobile có thanh điều hướng dưới), tự đổi theo dark mode của hệ điều hành, âm thanh phản hồi (tắt được). |

XP: hoàn thành bài lần đầu được 10 XP (ôn lại 5 XP), không sai câu nào thưởng thêm 5 XP; luyện tập 5 XP; thi thử 1 XP cho mỗi câu đúng.

## Thêm hoặc sửa câu hỏi

- **Lộ trình học:** sửa [content.py](content.py), dùng các hàm `mcq()`, `fill()`, `arrange()` (có hướng dẫn ở đầu file).
- **Đề thi:** thêm thư mục chứa `de-1.md`, `de-2.md`, … và `dap-an.md` theo đúng định dạng của các thư mục đề hiện có. Đặt thư mục cạnh `luyenthipython/`, rồi khai báo qua biến môi trường `EXAM_FOLDERS` (mặc định: `de_luyen_tap,de_nang_cao,de_data1002`).

Sau khi sửa, nạp lại vào database (tiến độ người học được giữ nguyên vì câu hỏi được nhận diện theo slug):

```bash
flask --app app seed
python -m unittest discover -s tests   # kiểm chứng đáp án bằng cách chạy thật đoạn code
```

`tests/test_content.py` chạy mọi câu "đoán output" (`out=True`) và mọi câu điền chỗ trống có `expect`, để chắc chắn đáp án khớp với Python thật.

## Cấu trúc

```
app.py            Route trang + JSON API (/api/runs, /check, /finish, /submit)
game.py           Luật chơi: tim, XP, streak, chấm đáp án
db.py             Kết nối SQLite, seed dữ liệu, lệnh CLI `seed` và `reset-db`
schema.sql        Lược đồ database
content.py        Ngân hàng câu hỏi của lộ trình
exam_import.py    Đọc đề thi markdown
templates/        Giao diện Jinja
static/           CSS và JS (lesson.js = màn hình học, exam.js = phòng thi)
tests/            unittest
```

Đáp án đúng không bao giờ được gửi xuống trình duyệt trước khi người học trả lời; mọi việc chấm điểm, trừ tim và cộng XP đều làm ở server.

## Biến môi trường

| Biến | Mặc định |
|---|---|
| `SECRET_KEY` | Tự sinh và lưu ở `instance/secret_key` |
| `DATABASE` | `instance/pyquest.db` |
| `EXAM_ROOT` | Thư mục cha của `luyenthipython/` |
| `EXAM_FOLDERS` | `de_luyen_tap,de_nang_cao,de_data1002` |
| `PORT` | `5000` |
