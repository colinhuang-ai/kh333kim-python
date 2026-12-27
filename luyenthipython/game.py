"""Luật chơi: tim, XP, chuỗi ngày (streak), chấm đáp án."""
import json
import random
import re
import time
from datetime import date, timedelta

MAX_HEARTS = 5
HEART_REGEN_SECONDS = 20 * 60
LESSON_XP = 10          # hoàn thành bài lần đầu
REPLAY_XP = 5           # ôn lại bài đã học
PERFECT_BONUS = 5       # không sai câu nào
PRACTICE_XP = 5         # luyện tập / ôn lỗi sai
PRACTICE_SIZE = 10
DAILY_GOALS = {10: "Thoải mái", 20: "Bình thường", 30: "Nghiêm túc", 50: "Cuồng nhiệt"}


def now_ts():
    return int(time.time())


def today():
    return date.today()


# ---------------------------------------------------------------- hearts

def sync_hearts(db, user):
    """Hồi tim theo thời gian. Trả về (số tim, số giây tới tim kế tiếp hoặc None)."""
    hearts, updated, now = user["hearts"], user["hearts_updated_at"], now_ts()
    if hearts >= MAX_HEARTS:
        return MAX_HEARTS, None
    gained = (now - updated) // HEART_REGEN_SECONDS
    if gained > 0:
        hearts = min(MAX_HEARTS, hearts + gained)
        updated = now if hearts == MAX_HEARTS else updated + gained * HEART_REGEN_SECONDS
        db.execute("UPDATE users SET hearts = ?, hearts_updated_at = ? WHERE id = ?",
                   (hearts, updated, user["id"]))
        db.commit()
    if hearts >= MAX_HEARTS:
        return MAX_HEARTS, None
    return hearts, HEART_REGEN_SECONDS - (now - updated)


def change_hearts(db, user_id, delta):
    user = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    hearts, _ = sync_hearts(db, user)
    new = max(0, min(MAX_HEARTS, hearts + delta))
    if new != hearts:
        # Bắt đầu đếm giờ hồi tim từ lúc rơi khỏi trạng thái đầy
        stamp = now_ts() if hearts == MAX_HEARTS or new == MAX_HEARTS else None
        if stamp:
            db.execute("UPDATE users SET hearts = ?, hearts_updated_at = ? WHERE id = ?",
                       (new, stamp, user_id))
        else:
            db.execute("UPDATE users SET hearts = ? WHERE id = ?", (new, user_id))
    return new


# ---------------------------------------------------------------- streak & xp

def effective_streak(user):
    """Streak chỉ còn hiệu lực nếu lần học gần nhất là hôm nay hoặc hôm qua."""
    last = user["last_active_date"]
    if last and date.fromisoformat(last) >= today() - timedelta(days=1):
        return user["streak"]
    return 0


def award_xp(db, user_id, amount, reason):
    """Cộng XP, ghi nhật ký, cập nhật streak. Trả về thông tin streak."""
    user = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    t = today()
    last = date.fromisoformat(user["last_active_date"]) if user["last_active_date"] else None
    if last == t:
        streak, extended = user["streak"], False
    elif last == t - timedelta(days=1):
        streak, extended = user["streak"] + 1, True
    else:
        streak, extended = 1, True
    longest = max(user["longest_streak"], streak)
    db.execute(
        "UPDATE users SET xp = xp + ?, streak = ?, longest_streak = ?, last_active_date = ? WHERE id = ?",
        (amount, streak, longest, t.isoformat(), user_id),
    )
    if amount:
        db.execute("INSERT INTO xp_log (user_id, amount, reason, day, created_at) VALUES (?, ?, ?, ?, ?)",
                   (user_id, amount, reason, t.isoformat(), now_ts()))
    return {"streak": streak, "extended": extended}


def xp_on_day(db, user_id, day):
    row = db.execute("SELECT COALESCE(SUM(amount), 0) FROM xp_log WHERE user_id = ? AND day = ?",
                     (user_id, day.isoformat())).fetchone()
    return row[0]


def xp_last_days(db, user_id, n=7):
    t = today()
    days = [t - timedelta(days=i) for i in range(n - 1, -1, -1)]
    return [{"day": d, "xp": xp_on_day(db, user_id, d)} for d in days]


def week_start():
    t = today()
    return t - timedelta(days=t.weekday())


# ---------------------------------------------------------------- questions

def _norm(text):
    return re.sub(r"\s+", "", str(text)).replace("'", '"')


def check_answer(q, answer):
    expected = json.loads(q["answer"])
    if answer is None:
        return False
    if q["type"] == "mcq":
        return isinstance(answer, int) and answer == expected
    if q["type"] == "fill":
        return _norm(answer) in {_norm(a) for a in expected}
    if q["type"] == "arrange":
        if not isinstance(answer, list):
            return False
        given = [str(t).rstrip() for t in answer]
        return any(given == [t.rstrip() for t in alt] for alt in expected)
    return False


def correct_answer_info(q):
    """Đáp án đúng để hiển thị khi người học trả lời sai (markdown)."""
    expected = json.loads(q["answer"])
    data = json.loads(q["data"])
    if q["type"] == "mcq":
        return {"index": expected, "text": data["options"][expected]}
    if q["type"] == "fill":
        return {"text": f"`{expected[0]}`"}
    joined = "\n".join(expected[0]) if data.get("lines") else " ".join(expected[0])
    return {"text": f"```python\n{joined}\n```" if data.get("lines") else f"`{joined}`"}


def public_question(q, shuffle=True):
    """Dữ liệu câu hỏi gửi cho trình duyệt: KHÔNG kèm đáp án."""
    data = json.loads(q["data"])
    out = {"id": q["id"], "type": q["type"], "prompt": q["prompt"], "code": q["code"]}
    if q["type"] == "mcq":
        out["options"] = data["options"]
    elif q["type"] == "arrange":
        tokens = list(data["tokens"])
        if shuffle:
            random.shuffle(tokens)
        out["tokens"] = tokens
        out["lines"] = data.get("lines", False)
    return out
