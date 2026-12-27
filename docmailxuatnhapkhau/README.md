# Đọc mail xuất nhập khẩu / hồ sơ ngân hàng lúc 7h sáng

Mỗi sáng 7h, script sẽ:

1. Đọc Gmail, **chỉ lấy email có nhãn** `Xuất nhập khẩu` hoặc `Hồ sơ ngân hàng` (đổi trong `.env`). Email khác bỏ qua, không đụng vào.
2. Sắp xếp: nhóm theo nhãn (thứ tự trong `WATCH_LABELS`), trong mỗi nhóm thì email cũ trước.
3. Lưu từng email vào CRM: tóm tắt, công ty, người liên hệ, loại chứng từ, số tham chiếu (tờ khai, B/L, L/C, invoice...), việc cần làm, mức ưu tiên.
4. Tạo **1 thư nháp trả lời** trong đúng thread Gmail. Script **không tự gửi**, bạn mở Gmail > Thư nháp để đọc lại rồi bấm gửi.
5. Gắn nhãn `CRM-Da-xu-ly` để lần sau không xử lý lại.

```
main.py          điều phối, sắp xếp, lịch chạy
gmail_client.py  Gmail API: đọc mail, nhãn, tạo nháp
crm.py           lưu SQLite (crm.db) + đẩy webhook sang CRM ngoài (tuỳ chọn)
drafter.py       phân tích + soạn trả lời bằng Claude, có mẫu soạn sẵn dự phòng
config.py        đọc cấu hình từ .env
run_7h.bat       file để Task Scheduler gọi
```

## Cài đặt (làm 1 lần)

```powershell
cd docmailxuatnhapkhau
pip install -r requirements.txt
copy .env.example .env      # rồi sửa nhãn, tên công ty, chữ ký
```

**Gmail API**

1. Vào Google Cloud Console, tạo project rồi bật **Gmail API**.
2. Mở *OAuth consent screen* và thêm email của bạn vào *Test users*.
3. Vào *Credentials*, chọn *Create OAuth client ID* > *Desktop app*. Tải file JSON về, đổi tên thành `credentials.json` và đặt vào thư mục này.
4. Đăng nhập: `python main.py --auth`. Trình duyệt sẽ mở để bạn cấp quyền, sau đó file `token.json` được tạo ra.

> Nếu app OAuth còn ở chế độ *Testing*, Google sẽ cho token hết hạn sau 7 ngày. Khi đó log sẽ báo lỗi đăng nhập. Muốn chạy lâu dài, chuyển app sang *In production*, hoặc chạy lại `--auth`.

**Claude (soạn nháp)**: chạy `ant auth login` hoặc đặt biến môi trường `ANTHROPIC_API_KEY`. Nếu không có, hoặc Claude bị lỗi, script tự dùng mẫu soạn sẵn trong `drafter.py`. Muốn tắt hẳn AI thì đặt `USE_AI=false`.

## Chạy thử

```powershell
python main.py --dry-run    # chỉ liệt kê email sẽ xử lý, không ghi gì
python main.py              # chạy thật 1 lần
```

Xem dữ liệu CRM: mở `crm.db` bằng DB Browser for SQLite, hoặc chạy:

```powershell
python -c "import sqlite3;[print(r) for r in sqlite3.connect('crm.db').execute('select received_at,category,company,subject,priority,draft_id from emails order by received_at')]"
```

## Hẹn giờ 7h sáng

**Windows (Task Scheduler).** Chạy PowerShell dưới user của bạn:

```powershell
$bat = "D:\Training\2026-11-1kh333kim-python\docmailxuatnhapkhau\run_7h.bat"
$action   = New-ScheduledTaskAction -Execute $bat
$trigger  = New-ScheduledTaskTrigger -Daily -At 7:00
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable   # máy tắt lúc 7h thì chạy bù khi bật
Register-ScheduledTask -TaskName "DocMailXNK" -Action $action -Trigger $trigger -Settings $settings
```

Để chạy thử ngay: `Start-ScheduledTask DocMailXNK`. Log ghi vào `logs\`.

**Linux / macOS (cron):** `0 7 * * * cd /duong-dan/docmailxuatnhapkhau && python3 main.py`

**Không dùng Task Scheduler:** để `python main.py --daemon` chạy nền. Script tự chờ đến `RUN_AT` mỗi ngày.

## Đẩy sang CRM khác

Điền `CRM_WEBHOOK_URL` (và `CRM_WEBHOOK_TOKEN` nếu cần) trong `.env`. Mỗi email sẽ được POST một lần dạng JSON:

```json
{"event": "email.ingested",
 "record": {"gmail_id": "...", "category": "XNK", "company": "...", "subject": "...",
            "reference_nums": ["..."], "summary": "...", "draft_id": "...", ...}}
```

Header `Idempotency-Key` chứa `gmail_id`, phía CRM dùng nó để chống trùng. Có thể nối vào HubSpot, Odoo hoặc Salesforce qua Zapier/Make/n8n, hoặc vào Google Sheet qua Apps Script.

## Chạy lại khi lỗi

- Email lỗi giữa chừng sẽ không bị gắn nhãn đã xử lý, nên lần chạy sau sẽ thử lại.
- Mỗi email chỉ có 1 nháp và chỉ được đẩy webhook 1 lần, vì `crm.db` lưu lại `draft_id` và `pushed_at`.
- Script quét `LOOKBACK_DAYS=3` ngày gần nhất, nên hôm nào máy tắt thì hôm sau vẫn xử lý bù.
