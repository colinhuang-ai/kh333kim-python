"""PyQuest: ứng dụng luyện thi Python phong cách Duolingo (Flask + SQLite).

Chạy:  python app.py          (hoặc: flask --app app run --debug)
"""
import json
import os
import random
import re
import secrets
from functools import wraps
from pathlib import Path

from flask import (Flask, abort, flash, g, jsonify, redirect, render_template,
                   request, session, url_for)
from werkzeug.security import check_password_hash, generate_password_hash

import db as database
import game
from db import get_db
from icons import ICONS

BASE_DIR = Path(__file__).resolve().parent
AVATAR_COLORS = ["#1cb0f6", "#58cc02", "#ce82ff", "#ff9600", "#ff4b4b", "#00cd9c", "#2b70c9", "#ff86d0"]


def create_app(test_config=None):
    app = Flask(__name__, instance_path=str(BASE_DIR / "instance"))
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    folders = os.environ.get("EXAM_FOLDERS", "de_luyen_tap,de_nang_cao,de_data1002")
    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY") or _load_secret(app.instance_path),
        DATABASE=os.environ.get("DATABASE", str(Path(app.instance_path) / "pyquest.db")),
        EXAM_ROOT=os.environ.get("EXAM_ROOT", str(BASE_DIR.parent)),
        EXAM_FOLDERS=[f.strip() for f in folders.split(",") if f.strip()],
        SESSION_COOKIE_SAMESITE="Lax",
        JSON_AS_ASCII=False,
    )
    if test_config:
        app.config.update(test_config)

    database.init_app(app)
    database.ensure_database(app)
    app.jinja_env.globals.update(ICONS=ICONS, MAX_HEARTS=game.MAX_HEARTS)
    app.jinja_env.filters["shade"] = shade
    register_routes(app)
    return app


def _load_secret(instance_path):
    path = Path(instance_path) / "secret_key"
    if not path.exists():
        path.write_text(secrets.token_hex(32))
    return path.read_text().strip()


def shade(hex_color, factor=0.82):
    """Làm tối màu (dùng cho bóng đổ 3D của nút)."""
    h = hex_color.lstrip("#")
    r, g_, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#{:02x}{:02x}{:02x}".format(int(r * factor), int(g_ * factor), int(b * factor))


# ---------------------------------------------------------------- helpers

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if g.user is None:
            if request.path.startswith("/api/"):
                return jsonify(error="unauthorized"), 401
            return redirect(url_for("login", next=request.path))
        return view(*args, **kwargs)
    return wrapped


def path_lessons(db, user_id):
    """Danh sách bài trong lộ trình kèm trạng thái done / current / locked."""
    rows = db.execute(
        """SELECT l.*, u.slug AS unit_slug,
                  (SELECT COUNT(*) FROM questions q WHERE q.lesson_id = l.id) AS n_questions
           FROM lessons l JOIN units u ON u.id = l.unit_id
           WHERE u.kind = 'path' ORDER BY u.position, l.position""").fetchall()
    done = {r["lesson_id"] for r in db.execute(
        "SELECT lesson_id FROM progress WHERE user_id = ?", (user_id,))}
    result, found_current = [], False
    for r in rows:
        if r["id"] in done:
            status = "done"
        elif not found_current:
            status, found_current = "current", True
        else:
            status = "locked"
        result.append({**dict(r), "status": status})
    return result


def lesson_status(db, user_id, lesson_id):
    for l in path_lessons(db, user_id):
        if l["id"] == lesson_id:
            return l["status"]
    return None


def practice_question_ids(db, user_id):
    ids = [r[0] for r in db.execute(
        "SELECT question_id FROM mistakes WHERE user_id = ? ORDER BY last_wrong_at DESC LIMIT ?",
        (user_id, game.PRACTICE_SIZE))]
    if len(ids) < game.PRACTICE_SIZE:
        pool = [r[0] for r in db.execute(
            """SELECT q.id FROM questions q JOIN progress p ON p.lesson_id = q.lesson_id
               JOIN lessons l ON l.id = q.lesson_id JOIN units u ON u.id = l.unit_id
               WHERE p.user_id = ? AND u.kind = 'path'""", (user_id,)) if r[0] not in ids]
        if not pool and not ids:
            pool = [r[0] for r in db.execute(
                """SELECT q.id FROM questions q JOIN lessons l ON l.id = q.lesson_id
                   JOIN units u ON u.id = l.unit_id WHERE u.kind = 'path'
                   ORDER BY u.position, l.position LIMIT 6""")]
        ids += random.sample(pool, min(len(pool), game.PRACTICE_SIZE - len(ids)))
    random.shuffle(ids)
    return ids


def fetch_questions(db, ids):
    if not ids:
        return []
    marks = ",".join("?" * len(ids))
    rows = {r["id"]: r for r in db.execute(f"SELECT * FROM questions WHERE id IN ({marks})", ids)}
    return [rows[i] for i in ids if i in rows]


def get_open_run(db, run_id, modes):
    run = db.execute("SELECT * FROM runs WHERE id = ? AND user_id = ?", (run_id, g.user["id"])).fetchone()
    if run is None or run["mode"] not in modes:
        abort(404)
    if run["finished_at"] is not None:
        abort(409)
    return run


def record_mistake(db, user_id, question_id):
    db.execute(
        """INSERT INTO mistakes (user_id, question_id, wrong_count, last_wrong_at) VALUES (?, ?, 1, ?)
           ON CONFLICT(user_id, question_id)
           DO UPDATE SET wrong_count = wrong_count + 1, last_wrong_at = excluded.last_wrong_at""",
        (user_id, question_id, game.now_ts()))


def save_progress(db, user_id, lesson_id, score):
    db.execute(
        """INSERT INTO progress (user_id, lesson_id, times_completed, best_score, last_completed_at)
           VALUES (?, ?, 1, ?, date('now', 'localtime'))
           ON CONFLICT(user_id, lesson_id) DO UPDATE SET
             times_completed = times_completed + 1,
             best_score = MAX(best_score, excluded.best_score),
             last_completed_at = excluded.last_completed_at""",
        (user_id, lesson_id, score))


def achievements(db, user):
    uid = user["id"]
    lessons_done = db.execute(
        """SELECT COUNT(*) FROM progress p JOIN lessons l ON l.id = p.lesson_id
           JOIN units u ON u.id = l.unit_id WHERE p.user_id = ? AND u.kind = 'path'""", (uid,)).fetchone()[0]
    total_lessons = db.execute(
        "SELECT COUNT(*) FROM lessons l JOIN units u ON u.id = l.unit_id WHERE u.kind = 'path'").fetchone()[0]
    perfect = db.execute(
        "SELECT COUNT(*) FROM runs WHERE user_id = ? AND mode = 'lesson' AND finished_at IS NOT NULL AND score = total",
        (uid,)).fetchone()[0]
    best_exam = db.execute(
        "SELECT MAX(score * 100 / total) FROM runs WHERE user_id = ? AND mode = 'exam' AND finished_at IS NOT NULL",
        (uid,)).fetchone()[0] or 0
    items = [
        ("Khởi đầu", "Hoàn thành bài học đầu tiên", "star", "#ffc800", min(lessons_done, 1), 1),
        ("Chăm chỉ", "Giữ chuỗi 3 ngày liên tiếp", "fire", "#ff9600", min(user["longest_streak"], 3), 3),
        ("Học giả", "Đạt 200 XP", "bolt", "#1cb0f6", min(user["xp"], 200), 200),
        ("Không tì vết", "Hoàn thành 5 bài không sai câu nào", "check", "#58cc02", min(perfect, 5), 5),
        ("Thủ khoa", "Đạt từ 90% điểm trong một đề thi thử", "trophy", "#ce82ff", min(best_exam, 90), 90),
        ("Bậc thầy Python", "Hoàn thành toàn bộ lộ trình", "school", "#ff4b4b",
         min(lessons_done, total_lessons), max(total_lessons, 1)),
    ]
    return [{"title": t, "desc": d, "icon": i, "color": c, "value": v, "target": tg, "done": v >= tg}
            for t, d, i, c, v, tg in items]


# ---------------------------------------------------------------- routes

def register_routes(app):

    @app.before_request
    def load_user():
        uid = session.get("user_id")
        g.user = None
        if uid is not None:
            g.user = get_db().execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()

    @app.context_processor
    def inject_stats():
        if g.get("user") is None:
            return {}
        db = get_db()
        hearts, next_heart = game.sync_hearts(db, g.user)
        return {"stats": {
            "hearts": hearts,
            "next_heart_min": (next_heart + 59) // 60 if next_heart else None,
            "streak": game.effective_streak(g.user),
            "xp": g.user["xp"],
            "xp_today": game.xp_on_day(db, g.user["id"], game.today()),
            "daily_goal": g.user["daily_goal"],
            "mistakes": db.execute("SELECT COUNT(*) FROM mistakes WHERE user_id = ?",
                                   (g.user["id"],)).fetchone()[0],
        }}

    # ------------------------------------------------------------ auth

    @app.route("/")
    def index():
        return redirect(url_for("learn" if g.user else "login"))

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if request.method == "POST":
            username = request.form.get("username", "").strip().lower()
            display = request.form.get("display_name", "").strip() or username
            password = request.form.get("password", "")
            error = None
            if not re.fullmatch(r"[a-z0-9_]{3,20}", username):
                error = "Tên đăng nhập gồm 3–20 ký tự: chữ thường, số hoặc dấu _."
            elif len(password) < 6:
                error = "Mật khẩu cần ít nhất 6 ký tự."
            elif len(display) > 30:
                error = "Tên hiển thị tối đa 30 ký tự."
            else:
                db = get_db()
                try:
                    cur = db.execute(
                        "INSERT INTO users (username, display_name, password_hash, avatar_color) VALUES (?, ?, ?, ?)",
                        (username, display, generate_password_hash(password), random.choice(AVATAR_COLORS)))
                    db.commit()
                except database.sqlite3.IntegrityError:
                    error = "Tên đăng nhập đã có người dùng."
                else:
                    session.clear()
                    session["user_id"] = cur.lastrowid
                    return redirect(url_for("learn"))
            flash(error)
        return render_template("auth.html", mode="register")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form.get("username", "").strip().lower()
            user = get_db().execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
            if user and check_password_hash(user["password_hash"], request.form.get("password", "")):
                session.clear()
                session["user_id"] = user["id"]
                target = request.args.get("next", "")
                return redirect(target if target.startswith("/") and not target.startswith("//") else url_for("learn"))
            flash("Sai tên đăng nhập hoặc mật khẩu.")
        return render_template("auth.html", mode="login")

    @app.route("/logout", methods=["POST"])
    def logout():
        session.clear()
        return redirect(url_for("login"))

    # ------------------------------------------------------------ pages

    @app.route("/learn")
    @login_required
    def learn():
        db = get_db()
        units = [dict(u) for u in db.execute("SELECT * FROM units WHERE kind = 'path' ORDER BY position")]
        lessons = path_lessons(db, g.user["id"])
        for u in units:
            u["lessons"] = [l for l in lessons if l["unit_id"] == u["id"]]
            u["done"] = all(l["status"] == "done" for l in u["lessons"])
        rank = db.execute(
            """SELECT COUNT(*) + 1 FROM (SELECT user_id, SUM(amount) s FROM xp_log WHERE day >= ?
               GROUP BY user_id) t WHERE t.s > (SELECT COALESCE(SUM(amount), 0) FROM xp_log
               WHERE user_id = ? AND day >= ?)""",
            (game.week_start().isoformat(), g.user["id"], game.week_start().isoformat())).fetchone()[0]
        return render_template("learn.html", units=units, week_rank=rank)

    @app.route("/lesson/<int:lesson_id>")
    @login_required
    def lesson(lesson_id):
        db = get_db()
        status = lesson_status(db, g.user["id"], lesson_id)
        if status is None:
            abort(404)
        if status == "locked":
            flash("Hãy hoàn thành các bài trước để mở khóa bài này.")
            return redirect(url_for("learn"))
        row = db.execute("SELECT l.title, u.title AS unit_title, u.color FROM lessons l JOIN units u ON u.id = l.unit_id WHERE l.id = ?",
                         (lesson_id,)).fetchone()
        cfg = {"mode": "lesson", "lessonId": lesson_id, "title": row["title"], "backUrl": url_for("learn")}
        return render_template("lesson.html", cfg=cfg)

    @app.route("/practice")
    @login_required
    def practice():
        cfg = {"mode": "practice", "lessonId": None, "title": "Luyện tập", "backUrl": url_for("learn")}
        return render_template("lesson.html", cfg=cfg)

    @app.route("/exams")
    @login_required
    def exams():
        db = get_db()
        sets = [dict(u) for u in db.execute("SELECT * FROM units WHERE kind = 'exam' ORDER BY position")]
        best = {r["lesson_id"]: r for r in db.execute("SELECT * FROM progress WHERE user_id = ?", (g.user["id"],))}
        for s in sets:
            s["exams"] = []
            for l in db.execute(
                    """SELECT l.*, (SELECT COUNT(*) FROM questions q WHERE q.lesson_id = l.id) AS n
                       FROM lessons l WHERE unit_id = ? ORDER BY position""", (s["id"],)):
                p = best.get(l["id"])
                s["exams"].append({**dict(l), "best": p["best_score"] if p else None,
                                   "attempts": p["times_completed"] if p else 0})
        history = db.execute(
            """SELECT r.*, l.title AS lesson_title, u.title AS set_title FROM runs r
               LEFT JOIN lessons l ON l.id = r.lesson_id LEFT JOIN units u ON u.id = l.unit_id
               WHERE r.user_id = ? AND r.mode = 'exam' AND r.finished_at IS NOT NULL
               ORDER BY r.finished_at DESC LIMIT 8""", (g.user["id"],)).fetchall()
        return render_template("exams.html", sets=sets, history=history)

    @app.route("/exam/<int:lesson_id>")
    @login_required
    def exam(lesson_id):
        row = get_db().execute(
            """SELECT l.*, u.title AS set_title FROM lessons l JOIN units u ON u.id = l.unit_id
               WHERE l.id = ? AND u.kind = 'exam'""", (lesson_id,)).fetchone()
        if row is None:
            abort(404)
        cfg = {"lessonId": lesson_id, "unitId": None, "title": f"{row['set_title']} · {row['title']}",
               "backUrl": url_for("exams")}
        return render_template("exam.html", cfg=cfg)

    @app.route("/exam/random/<int:unit_id>")
    @login_required
    def exam_random(unit_id):
        row = get_db().execute("SELECT * FROM units WHERE id = ? AND kind = 'exam'", (unit_id,)).fetchone()
        if row is None:
            abort(404)
        cfg = {"lessonId": None, "unitId": unit_id, "title": f"{row['title']} · Đề ngẫu nhiên",
               "backUrl": url_for("exams")}
        return render_template("exam.html", cfg=cfg)

    @app.route("/leaderboard")
    @login_required
    def leaderboard():
        db = get_db()
        scope = request.args.get("scope", "week")
        if scope == "all":
            rows = db.execute(
                "SELECT id, display_name, username, avatar_color, xp AS score FROM users ORDER BY xp DESC, id LIMIT 50").fetchall()
        else:
            scope = "week"
            rows = db.execute(
                """SELECT u.id, u.display_name, u.username, u.avatar_color, COALESCE(SUM(x.amount), 0) AS score
                   FROM users u LEFT JOIN xp_log x ON x.user_id = u.id AND x.day >= ?
                   GROUP BY u.id ORDER BY score DESC, u.id LIMIT 50""",
                (game.week_start().isoformat(),)).fetchall()
        return render_template("leaderboard.html", rows=rows, scope=scope)

    @app.route("/profile", methods=["GET", "POST"])
    @login_required
    def profile():
        db = get_db()
        if request.method == "POST":
            goal = request.form.get("daily_goal", type=int)
            name = request.form.get("display_name", "").strip()
            if goal in game.DAILY_GOALS:
                db.execute("UPDATE users SET daily_goal = ? WHERE id = ?", (goal, g.user["id"]))
            if 0 < len(name) <= 30:
                db.execute("UPDATE users SET display_name = ? WHERE id = ?", (name, g.user["id"]))
            db.commit()
            flash("Đã lưu thay đổi.")
            return redirect(url_for("profile"))
        uid = g.user["id"]
        lessons_done = db.execute(
            """SELECT COUNT(*) FROM progress p JOIN lessons l ON l.id = p.lesson_id
               JOIN units u ON u.id = l.unit_id WHERE p.user_id = ? AND u.kind = 'path'""", (uid,)).fetchone()[0]
        exams_taken = db.execute(
            "SELECT COUNT(*) FROM runs WHERE user_id = ? AND mode = 'exam' AND finished_at IS NOT NULL", (uid,)).fetchone()[0]
        week = game.xp_last_days(db, uid, 7)
        return render_template("profile.html", lessons_done=lessons_done, exams_taken=exams_taken, week=week,
                               week_max=max([d["xp"] for d in week] + [g.user["daily_goal"]]),
                               goals=game.DAILY_GOALS, badges=achievements(db, g.user))

    # ------------------------------------------------------------ API

    @app.post("/api/runs")
    @login_required
    def api_start_run():
        db = get_db()
        data = request.get_json(silent=True) or {}
        mode = data.get("mode")
        uid = g.user["id"]
        lesson_id, time_limit, title = None, None, ""

        if mode == "lesson":
            lesson_id = data.get("lesson_id")
            if lesson_status(db, uid, lesson_id) not in ("done", "current"):
                return jsonify(error="locked"), 403
            hearts, _ = game.sync_hearts(db, g.user)
            if hearts <= 0:
                return jsonify(error="no_hearts"), 403
            ids = [r[0] for r in db.execute("SELECT id FROM questions WHERE lesson_id = ? ORDER BY position", (lesson_id,))]
            random.shuffle(ids)
        elif mode == "practice":
            ids = practice_question_ids(db, uid)
        elif mode == "exam":
            if data.get("lesson_id"):
                lesson = db.execute(
                    """SELECT l.* FROM lessons l JOIN units u ON u.id = l.unit_id
                       WHERE l.id = ? AND u.kind = 'exam'""", (data["lesson_id"],)).fetchone()
                if lesson is None:
                    abort(404)
                lesson_id, time_limit = lesson["id"], lesson["time_limit"]
                ids = [r[0] for r in db.execute("SELECT id FROM questions WHERE lesson_id = ? ORDER BY position", (lesson_id,))]
            else:
                unit_id = data.get("unit_id")
                first = db.execute(
                    """SELECT l.time_limit, (SELECT COUNT(*) FROM questions q WHERE q.lesson_id = l.id) AS n
                       FROM lessons l WHERE l.unit_id = ? ORDER BY position LIMIT 1""", (unit_id,)).fetchone()
                if first is None:
                    abort(404)
                pool = [r[0] for r in db.execute(
                    "SELECT q.id FROM questions q JOIN lessons l ON l.id = q.lesson_id WHERE l.unit_id = ?", (unit_id,))]
                ids = random.sample(pool, min(first["n"], len(pool)))
                time_limit = first["time_limit"]
        else:
            return jsonify(error="bad_mode"), 400

        if not ids:
            return jsonify(error="empty"), 400
        cur = db.execute(
            "INSERT INTO runs (user_id, lesson_id, mode, question_ids, started_at) VALUES (?, ?, ?, ?, ?)",
            (uid, lesson_id, mode, json.dumps(ids), game.now_ts()))
        db.commit()
        hearts, _ = game.sync_hearts(db, db.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone())
        return jsonify(run_id=cur.lastrowid, mode=mode, hearts=hearts, time_limit=time_limit, title=title,
                       questions=[game.public_question(q) for q in fetch_questions(db, ids)])

    @app.post("/api/runs/<int:run_id>/check")
    @login_required
    def api_check(run_id):
        db = get_db()
        run = get_open_run(db, run_id, ("lesson", "practice"))
        data = request.get_json(silent=True) or {}
        qid = data.get("question_id")
        if qid not in json.loads(run["question_ids"]):
            return jsonify(error="bad_question"), 400
        uid = g.user["id"]
        hearts, _ = game.sync_hearts(db, g.user)
        if run["mode"] == "lesson" and hearts <= 0:
            return jsonify(error="no_hearts", hearts=0), 403

        q = db.execute("SELECT * FROM questions WHERE id = ?", (qid,)).fetchone()
        answer = data.get("answer")
        correct = game.check_answer(q, answer)
        db.execute("INSERT INTO run_answers (run_id, question_id, answer, correct, created_at) VALUES (?, ?, ?, ?, ?)",
                   (run_id, qid, json.dumps(answer, ensure_ascii=False), int(correct), game.now_ts()))
        if correct:
            if run["mode"] == "practice":
                db.execute("DELETE FROM mistakes WHERE user_id = ? AND question_id = ?", (uid, qid))
        else:
            record_mistake(db, uid, qid)
            if run["mode"] == "lesson":
                hearts = game.change_hearts(db, uid, -1)
        db.commit()
        return jsonify(correct=correct, solution=game.correct_answer_info(q),
                       explanation=q["explanation"], hearts=hearts)

    @app.post("/api/runs/<int:run_id>/finish")
    @login_required
    def api_finish(run_id):
        db = get_db()
        run = get_open_run(db, run_id, ("lesson", "practice"))
        uid = g.user["id"]
        qids = json.loads(run["question_ids"])
        first, solved, wrong = {}, set(), 0
        for a in db.execute("SELECT question_id, correct FROM run_answers WHERE run_id = ? ORDER BY id", (run_id,)):
            first.setdefault(a["question_id"], bool(a["correct"]))
            if a["correct"]:
                solved.add(a["question_id"])
            else:
                wrong += 1
        if not set(qids) <= solved:
            return jsonify(error="incomplete"), 400

        score = sum(1 for q in qids if first.get(q))
        perfect = wrong == 0
        if run["mode"] == "lesson":
            replay = db.execute("SELECT 1 FROM progress WHERE user_id = ? AND lesson_id = ?",
                                (uid, run["lesson_id"])).fetchone() is not None
            xp = (game.REPLAY_XP if replay else game.LESSON_XP) + (game.PERFECT_BONUS if perfect else 0)
            save_progress(db, uid, run["lesson_id"], score)
        else:
            xp = game.PRACTICE_XP
            game.change_hearts(db, uid, +1)
        streak = game.award_xp(db, uid, xp, run["mode"])
        now = game.now_ts()
        db.execute("UPDATE runs SET finished_at = ?, score = ?, total = ?, xp = ? WHERE id = ?",
                   (now, score, len(qids), xp, run_id))
        db.commit()
        user = db.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()
        return jsonify(xp=xp, perfect=perfect, accuracy=round(100 * score / len(qids)),
                       duration=now - run["started_at"], streak=streak["streak"],
                       streak_extended=streak["extended"], hearts=game.sync_hearts(db, user)[0],
                       xp_today=game.xp_on_day(db, uid, game.today()), daily_goal=user["daily_goal"])

    @app.post("/api/runs/<int:run_id>/submit")
    @login_required
    def api_submit_exam(run_id):
        db = get_db()
        run = get_open_run(db, run_id, ("exam",))
        uid = g.user["id"]
        answers = (request.get_json(silent=True) or {}).get("answers", {})
        qids = json.loads(run["question_ids"])
        review, score, now = [], 0, game.now_ts()
        for q in fetch_questions(db, qids):
            given = answers.get(str(q["id"]))
            correct = game.check_answer(q, given)
            score += correct
            db.execute("INSERT INTO run_answers (run_id, question_id, answer, correct, created_at) VALUES (?, ?, ?, ?, ?)",
                       (run_id, q["id"], json.dumps(given), int(correct), now))
            if not correct:
                record_mistake(db, uid, q["id"])
            review.append({**game.public_question(q, shuffle=False), "given": given, "correct": correct,
                           "answer": json.loads(q["answer"]), "explanation": q["explanation"], "topic": q["topic"]})
        xp = score
        if run["lesson_id"]:
            save_progress(db, uid, run["lesson_id"], score)
        streak = game.award_xp(db, uid, xp, "exam")
        db.execute("UPDATE runs SET finished_at = ?, score = ?, total = ?, xp = ? WHERE id = ?",
                   (now, score, len(qids), xp, run_id))
        db.commit()
        return jsonify(score=score, total=len(qids), xp=xp, duration=now - run["started_at"],
                       streak=streak["streak"], streak_extended=streak["extended"], review=review)

    @app.errorhandler(404)
    def not_found(_e):
        if request.path.startswith("/api/"):
            return jsonify(error="not_found"), 404
        return render_template("error.html", code=404, message="Không tìm thấy trang bạn cần."), 404


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5000)))
