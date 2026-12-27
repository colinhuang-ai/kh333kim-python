"""Lưu email vào CRM.

- Luôn lưu vào SQLite cục bộ (crm.db) - đây vừa là CRM mặc định, vừa là sổ ghi
  để biết email nào đã tạo nháp / đã đẩy lên CRM ngoài, tránh làm trùng.
- Nếu khai báo CRM_WEBHOOK_URL thì đẩy thêm bản ghi (JSON) lên CRM ngoài
  (HubSpot/Odoo/Salesforce/Google Apps Script... qua webhook hoặc API trung gian).
"""
from __future__ import annotations

import json
import sqlite3
import urllib.request
from datetime import datetime
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS emails (
    gmail_id        TEXT PRIMARY KEY,
    thread_id       TEXT,
    category        TEXT,
    label_name      TEXT,
    received_at     TEXT,
    from_name       TEXT,
    from_email      TEXT,
    subject         TEXT,
    company         TEXT,
    contact_name    TEXT,
    doc_type        TEXT,
    reference_nums  TEXT,
    priority        TEXT,
    summary         TEXT,
    action_items    TEXT,
    attachments     TEXT,
    draft_id        TEXT,
    draft_source    TEXT,
    pushed_at       TEXT,
    created_at      TEXT,
    updated_at      TEXT
);
"""


class LocalCRM:
    def __init__(self, db_path: Path):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)

    def get(self, gmail_id: str) -> sqlite3.Row | None:
        return self.conn.execute("SELECT * FROM emails WHERE gmail_id = ?", (gmail_id,)).fetchone()

    def upsert(self, record: dict) -> None:
        now = datetime.now().isoformat(timespec="seconds")
        row = {**record, "updated_at": now}
        row.setdefault("created_at", now)
        for key in ("reference_nums", "action_items", "attachments"):
            if isinstance(row.get(key), list):
                row[key] = json.dumps(row[key], ensure_ascii=False)
        cols = list(row)
        updates = ", ".join(f"{c}=excluded.{c}" for c in cols if c not in ("gmail_id", "created_at"))
        self.conn.execute(
            f"INSERT INTO emails ({', '.join(cols)}) VALUES ({', '.join('?' * len(cols))}) "
            f"ON CONFLICT(gmail_id) DO UPDATE SET {updates}",
            [row[c] for c in cols],
        )
        self.conn.commit()

    def set_field(self, gmail_id: str, field: str, value: str) -> None:
        assert field in ("draft_id", "draft_source", "pushed_at")
        self.conn.execute(
            f"UPDATE emails SET {field} = ?, updated_at = ? WHERE gmail_id = ?",
            (value, datetime.now().isoformat(timespec="seconds"), gmail_id),
        )
        self.conn.commit()

    def close(self) -> None:
        self.conn.close()


def push_webhook(url: str, token: str, record: dict) -> None:
    """POST bản ghi lên CRM ngoài. gmail_id dùng làm khoá chống trùng phía CRM."""
    data = json.dumps({"event": "email.ingested", "record": record}, ensure_ascii=False).encode()
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Content-Type", "application/json; charset=utf-8")
    req.add_header("Idempotency-Key", record["gmail_id"])
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        if resp.status >= 300:
            raise RuntimeError(f"CRM webhook trả về HTTP {resp.status}")
