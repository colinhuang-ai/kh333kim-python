"""Cấu hình đọc từ file .env (xem .env.example)."""
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def _env(name: str, default: str = "") -> str:
    return os.getenv(name, default).strip()


def _parse_labels(raw: str) -> dict[str, str]:
    """'Xuất nhập khẩu=XNK;Hồ sơ ngân hàng=NGAN_HANG' -> {'Xuất nhập khẩu': 'XNK', ...}

    Thứ tự khai báo cũng là thứ tự ưu tiên khi sắp xếp email.
    """
    result: dict[str, str] = {}
    for item in raw.split(";"):
        if "=" in item:
            label, category = item.split("=", 1)
            if label.strip():
                result[label.strip()] = category.strip() or label.strip()
    return result


# --- Gmail ---
GOOGLE_CREDENTIALS = BASE_DIR / _env("GOOGLE_CREDENTIALS", "credentials.json")
GOOGLE_TOKEN = BASE_DIR / _env("GOOGLE_TOKEN", "token.json")

WATCH_LABELS = _parse_labels(
    _env("WATCH_LABELS", "Xuất nhập khẩu=XNK;Hồ sơ ngân hàng=NGAN_HANG")
)
CATEGORY_NAMES = {
    "XNK": "Xuất nhập khẩu",
    "NGAN_HANG": "Hồ sơ ngân hàng",
}
# Nhãn gắn vào email sau khi xử lý xong, để lần chạy sau không xử lý lại.
PROCESSED_LABEL = _env("PROCESSED_LABEL", "CRM-Da-xu-ly")
# Quét email trong N ngày gần nhất (lớn hơn 1 để bù cho hôm máy tắt / lỗi mạng).
LOOKBACK_DAYS = int(_env("LOOKBACK_DAYS", "3"))
MAX_EMAILS_PER_LABEL = int(_env("MAX_EMAILS_PER_LABEL", "100"))

# --- CRM ---
CRM_DB_PATH = BASE_DIR / _env("CRM_DB_PATH", "crm.db")
CRM_WEBHOOK_URL = _env("CRM_WEBHOOK_URL")  # để trống = chỉ lưu SQLite
CRM_WEBHOOK_TOKEN = _env("CRM_WEBHOOK_TOKEN")

# --- Soạn nháp ---
USE_AI = _env("USE_AI", "true").lower() in ("1", "true", "yes", "on")
ANTHROPIC_MODEL = _env("ANTHROPIC_MODEL", "claude-opus-5-5")
COMPANY_NAME = _env("COMPANY_NAME", "Công ty chúng tôi")
SIGNATURE = _env("SIGNATURE", "Trân trọng,\\nPhòng Xuất nhập khẩu").replace("\\n", "\n")
MAX_BODY_CHARS = int(_env("MAX_BODY_CHARS", "30000"))

# --- Lịch chạy ---
RUN_AT = _env("RUN_AT", "07:00")
LOG_DIR = BASE_DIR / "logs"
