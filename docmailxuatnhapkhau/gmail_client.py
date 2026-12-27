"""Đọc email, quản lý nhãn và tạo thư nháp qua Gmail API."""
from __future__ import annotations

import base64
import html
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from email.message import EmailMessage
from email.utils import formataddr, parseaddr
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# gmail.modify: đọc mail, gắn nhãn, tạo nháp. KHÔNG có quyền xoá vĩnh viễn.
SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]


@dataclass
class Email:
    id: str
    thread_id: str
    message_id_header: str
    references: str
    subject: str
    from_name: str
    from_email: str
    reply_to: str
    date: datetime
    snippet: str
    body: str
    label_ids: list[str]
    attachments: list[str] = field(default_factory=list)
    category: str = ""
    label_name: str = ""


def login(credentials_path: Path, token_path: Path, interactive: bool) -> Credentials:
    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if creds and creds.valid:
        return creds
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    else:
        if not interactive:
            raise RuntimeError(
                "Chưa đăng nhập Gmail hoặc token đã hết hạn. "
                "Chạy 1 lần: python main.py --auth"
            )
        if not credentials_path.exists():
            raise FileNotFoundError(
                f"Không thấy {credentials_path.name}. Tải OAuth client (Desktop app) "
                "từ Google Cloud Console và đặt vào thư mục này."
            )
        flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), SCOPES)
        creds = flow.run_local_server(port=0)
    token_path.write_text(creds.to_json(), encoding="utf-8")
    return creds


class GmailClient:
    def __init__(self, credentials_path: Path, token_path: Path, interactive: bool = False):
        creds = login(credentials_path, token_path, interactive)
        self.service = build("gmail", "v1", credentials=creds, cache_discovery=False)
        self._users = self.service.users()

    # ---------- tài khoản & nhãn ----------
    def my_address(self) -> str:
        return self._users.getProfile(userId="me").execute()["emailAddress"].lower()

    def labels(self) -> dict[str, str]:
        """Tên nhãn -> id nhãn."""
        items = self._users.labels().list(userId="me").execute().get("labels", [])
        return {lb["name"]: lb["id"] for lb in items}

    def get_or_create_label(self, name: str) -> str:
        existing = self.labels().get(name)
        if existing:
            return existing
        body = {"name": name, "labelListVisibility": "labelShow", "messageListVisibility": "show"}
        return self._users.labels().create(userId="me", body=body).execute()["id"]

    def add_label(self, message_id: str, label_id: str) -> None:
        self._users.messages().modify(
            userId="me", id=message_id, body={"addLabelIds": [label_id]}
        ).execute()

    # ---------- đọc email ----------
    def list_message_ids(self, label_id: str, lookback_days: int, max_results: int) -> list[str]:
        ids: list[str] = []
        page_token = None
        while len(ids) < max_results:
            resp = self._users.messages().list(
                userId="me",
                labelIds=[label_id],
                q=f"newer_than:{lookback_days}d -in:drafts",
                maxResults=min(100, max_results - len(ids)),
                pageToken=page_token,
            ).execute()
            ids.extend(m["id"] for m in resp.get("messages", []))
            page_token = resp.get("nextPageToken")
            if not page_token:
                break
        return ids

    def get_email(self, message_id: str) -> Email:
        msg = self._users.messages().get(userId="me", id=message_id, format="full").execute()
        payload = msg.get("payload", {})
        headers = {h["name"].lower(): h["value"] for h in payload.get("headers", [])}

        plain, htmls, attachments = [], [], []
        _walk_parts(payload, plain, htmls, attachments)
        body = "\n".join(plain).strip() or _html_to_text("\n".join(htmls))

        from_name, from_email = parseaddr(headers.get("from", ""))
        received = datetime.fromtimestamp(int(msg.get("internalDate", "0")) / 1000, tz=timezone.utc)

        return Email(
            id=msg["id"],
            thread_id=msg["threadId"],
            message_id_header=headers.get("message-id", ""),
            references=headers.get("references", ""),
            subject=headers.get("subject", "(không tiêu đề)"),
            from_name=from_name,
            from_email=from_email.lower(),
            reply_to=headers.get("reply-to", ""),
            date=received.astimezone(),
            snippet=html.unescape(msg.get("snippet", "")),
            body=body,
            label_ids=msg.get("labelIds", []),
            attachments=attachments,
        )

    # ---------- tạo nháp ----------
    def create_reply_draft(self, email: Email, body: str) -> str:
        reply = EmailMessage()
        reply["To"] = email.reply_to or formataddr((email.from_name, email.from_email))
        subject = email.subject
        reply["Subject"] = subject if subject.lower().startswith("re:") else f"Re: {subject}"
        if email.message_id_header:
            reply["In-Reply-To"] = email.message_id_header
            reply["References"] = f"{email.references} {email.message_id_header}".strip()
        reply.set_content(body)

        raw = base64.urlsafe_b64encode(reply.as_bytes()).decode()
        draft = self._users.drafts().create(
            userId="me", body={"message": {"raw": raw, "threadId": email.thread_id}}
        ).execute()
        return draft["id"]


# ---------- tiện ích parse MIME ----------
def _decode_part(part: dict) -> str:
    data = part.get("body", {}).get("data", "")
    raw = base64.urlsafe_b64decode(data + "=" * (-len(data) % 4))
    charset = "utf-8"
    for h in part.get("headers", []):
        if h["name"].lower() == "content-type":
            m = re.search(r'charset="?([\w-]+)"?', h["value"], re.I)
            if m:
                charset = m.group(1)
    try:
        return raw.decode(charset, errors="replace")
    except LookupError:
        return raw.decode("utf-8", errors="replace")


def _walk_parts(part: dict, plain: list, htmls: list, attachments: list) -> None:
    if part.get("filename"):
        attachments.append(part["filename"])
        return
    for child in part.get("parts", []) or []:
        _walk_parts(child, plain, htmls, attachments)
    if part.get("parts") or not part.get("body", {}).get("data"):
        return
    mime = part.get("mimeType", "")
    if mime == "text/plain":
        plain.append(_decode_part(part))
    elif mime == "text/html":
        htmls.append(_decode_part(part))


def _html_to_text(text: str) -> str:
    text = re.sub(r"(?is)<(script|style).*?</\1>", "", text)
    text = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</tr>|</li>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = re.sub(r"[ \t]+", " ", text)
    return re.sub(r"\n\s*\n+", "\n\n", text).strip()
