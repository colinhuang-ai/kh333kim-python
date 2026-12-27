"""Xử lý email xuất nhập khẩu / hồ sơ ngân hàng mỗi sáng.

Luồng mỗi lần chạy:
  1. Đọc email trong Gmail có nhãn nằm trong WATCH_LABELS (email khác: bỏ qua).
  2. Sắp xếp: theo thứ tự nhãn trong WATCH_LABELS, rồi email cũ trước.
  3. Lưu từng email vào CRM.
  4. Tạo 1 thư nháp trả lời trong cùng thread (KHÔNG tự gửi).
  5. Gắn nhãn PROCESSED_LABEL để lần sau không xử lý lại.

Cách chạy:
  python main.py --auth      # lần đầu: đăng nhập Gmail
  python main.py --dry-run   # xem danh sách sẽ xử lý, không ghi gì
  python main.py             # chạy 1 lần (Task Scheduler gọi lệnh này lúc 7h)
  python main.py --daemon    # tự chờ đến RUN_AT (mặc định 07:00) mỗi ngày
"""
from __future__ import annotations

import argparse
import logging
import sys
import time
from datetime import datetime, timedelta

import config
from crm import LocalCRM, push_webhook
from drafter import Drafter
from gmail_client import Email, GmailClient

log = logging.getLogger("docmail")


def setup_logging() -> None:
    config.LOG_DIR.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)-7s %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(
                config.LOG_DIR / f"run_{datetime.now():%Y%m%d}.log", encoding="utf-8"
            ),
        ],
    )
    for noisy in ("googleapiclient", "httpx", "httpx2", "anthropic"):
        logging.getLogger(noisy).setLevel(logging.WARNING)


def collect_emails(gmail: GmailClient, processed_label_id: str | None, me: str) -> list[Email]:
    """Lấy email có nhãn cần theo dõi, chưa xử lý, rồi sắp xếp."""
    all_labels = gmail.labels()
    priority = {cat: i for i, cat in enumerate(config.WATCH_LABELS.values())}

    found: dict[str, tuple[str, str]] = {}  # gmail_id -> (tên nhãn, danh mục)
    for label_name, category in config.WATCH_LABELS.items():
        label_id = all_labels.get(label_name)
        if not label_id:
            log.warning("Không có nhãn Gmail '%s' - bỏ qua nhãn này.", label_name)
            continue
        ids = gmail.list_message_ids(label_id, config.LOOKBACK_DAYS, config.MAX_EMAILS_PER_LABEL)
        log.info("Nhãn '%s': %d email trong %d ngày gần nhất.", label_name, len(ids), config.LOOKBACK_DAYS)
        for mid in ids:
            found.setdefault(mid, (label_name, category))  # email có 2 nhãn: lấy nhãn ưu tiên hơn

    emails: list[Email] = []
    for mid, (label_name, category) in found.items():
        email = gmail.get_email(mid)
        if processed_label_id and processed_label_id in email.label_ids:
            continue
        if email.from_email == me:  # thư do chính mình gửi đi
            continue
        email.label_name, email.category = label_name, category
        emails.append(email)

    emails.sort(key=lambda e: (priority.get(e.category, 99), e.date))
    return emails


def process_email(email: Email, gmail: GmailClient, crm: LocalCRM, drafter: Drafter,
                  processed_label_id: str) -> None:
    existing = crm.get(email.id)
    analysis = drafter.analyze(email)

    # 1) Lưu CRM (SQLite)
    record = {
        "gmail_id": email.id,
        "thread_id": email.thread_id,
        "category": email.category,
        "label_name": email.label_name,
        "received_at": email.date.isoformat(timespec="seconds"),
        "from_name": email.from_name,
        "from_email": email.from_email,
        "subject": email.subject,
        "company": analysis.company,
        "contact_name": analysis.contact_name,
        "doc_type": analysis.doc_type,
        "reference_nums": analysis.reference_numbers,
        "priority": analysis.priority,
        "summary": analysis.summary,
        "action_items": analysis.action_items,
        "attachments": email.attachments,
    }
    crm.upsert(record)

    # 2) Tạo nháp (chỉ 1 nháp cho mỗi email, kể cả khi chạy lại sau lỗi)
    draft_id = existing["draft_id"] if existing and existing["draft_id"] else None
    if not draft_id:
        draft_id = gmail.create_reply_draft(email, analysis.reply_body)
        crm.set_field(email.id, "draft_id", draft_id)
        crm.set_field(email.id, "draft_source", analysis.source)

    # 3) Đẩy lên CRM ngoài (nếu có cấu hình)
    if config.CRM_WEBHOOK_URL and not (existing and existing["pushed_at"]):
        push_webhook(config.CRM_WEBHOOK_URL, config.CRM_WEBHOOK_TOKEN,
                     {**record, "draft_id": draft_id, "draft_source": analysis.source})
        crm.set_field(email.id, "pushed_at", datetime.now().isoformat(timespec="seconds"))

    # 4) Đánh dấu đã xử lý
    gmail.add_label(email.id, processed_label_id)
    log.info("  -> CRM ok | nháp %s (%s) | %s", draft_id, analysis.source, analysis.summary[:80])


def run_once(dry_run: bool = False, interactive: bool = False) -> int:
    log.info("===== Bắt đầu quét email (%s) =====", "DRY-RUN" if dry_run else "thật")
    gmail = GmailClient(config.GOOGLE_CREDENTIALS, config.GOOGLE_TOKEN, interactive)
    me = gmail.my_address()

    if dry_run:
        processed_label_id = gmail.labels().get(config.PROCESSED_LABEL)
    else:
        processed_label_id = gmail.get_or_create_label(config.PROCESSED_LABEL)

    emails = collect_emails(gmail, processed_label_id, me)
    log.info("Có %d email cần xử lý (các email khác đã bỏ qua).", len(emails))

    if dry_run:
        for i, e in enumerate(emails, 1):
            log.info("%2d. [%s] %s | %s | %s", i, e.category, e.date.strftime("%d/%m %H:%M"),
                     e.from_email, e.subject)
        return 0

    crm = LocalCRM(config.CRM_DB_PATH)
    drafter = Drafter(config.USE_AI)
    ok = failed = 0
    try:
        for i, email in enumerate(emails, 1):
            log.info("%d/%d [%s] %s - %s", i, len(emails), email.category, email.from_email, email.subject)
            try:
                process_email(email, gmail, crm, drafter, processed_label_id)
                ok += 1
            except Exception:
                failed += 1
                log.exception("  -> LỖI, sẽ thử lại ở lần chạy sau.")
    finally:
        crm.close()

    log.info("===== Xong: %d thành công, %d lỗi =====", ok, failed)
    return 1 if failed else 0


def seconds_until(hhmm: str) -> float:
    hour, minute = map(int, hhmm.split(":"))
    now = datetime.now()
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if target <= now:
        target += timedelta(days=1)
    return (target - now).total_seconds()


def daemon() -> None:
    log.info("Chế độ daemon: chạy mỗi ngày lúc %s. Ctrl+C để dừng.", config.RUN_AT)
    while True:
        wait = seconds_until(config.RUN_AT)
        log.info("Lần chạy tiếp theo sau %.1f giờ.", wait / 3600)
        time.sleep(wait)
        try:
            run_once()
        except Exception:
            log.exception("Lần chạy bị lỗi.")


def main() -> int:
    for stream in (sys.stdout, sys.stderr):  # console Windows mặc định không in được tiếng Việt
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--auth", action="store_true", help="đăng nhập Gmail (mở trình duyệt)")
    parser.add_argument("--dry-run", action="store_true", help="chỉ liệt kê, không ghi CRM/nháp/nhãn")
    parser.add_argument("--daemon", action="store_true", help="chạy nền, tự chạy lúc RUN_AT mỗi ngày")
    args = parser.parse_args()

    setup_logging()
    if args.auth:
        gmail = GmailClient(config.GOOGLE_CREDENTIALS, config.GOOGLE_TOKEN, interactive=True)
        log.info("Đăng nhập thành công: %s", gmail.my_address())
        return 0
    if args.daemon:
        daemon()
        return 0
    return run_once(dry_run=args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
