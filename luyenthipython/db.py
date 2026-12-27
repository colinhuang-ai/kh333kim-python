"""Kết nối SQLite, khởi tạo schema và nạp dữ liệu câu hỏi."""
import json
import sqlite3
from pathlib import Path

import click
from flask import current_app, g

from content import UNITS
from exam_import import SET_COLORS, find_exam_sets

BASE_DIR = Path(__file__).resolve().parent


def connect(path):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_db():
    if "db" not in g:
        g.db = connect(current_app.config["DATABASE"])
    return g.db


def close_db(_exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


# ---------------------------------------------------------------- seeding

def _upsert(db, table, slug, fields):
    cols = ["slug", *fields]
    placeholders = ", ".join("?" for _ in cols)
    updates = ", ".join(f"{c} = excluded.{c}" for c in fields)
    db.execute(
        f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({placeholders}) "
        f"ON CONFLICT(slug) DO UPDATE SET {updates}",
        [slug, *fields.values()],
    )
    return db.execute(f"SELECT id FROM {table} WHERE slug = ?", (slug,)).fetchone()["id"]


def _question_fields(q):
    if q["type"] == "mcq":
        data, answer = {"options": q["options"]}, q["answer"]
    elif q["type"] == "fill":
        data, answer = {}, q["answers"]
    elif q["type"] == "arrange":
        data = {"tokens": q["answer"] + q["distractors"], "lines": q["lines"]}
        answer = [q["answer"], *q["alts"]]
    else:
        raise ValueError(f"Loại câu hỏi không hợp lệ: {q['type']}")
    return {
        "type": q["type"],
        "prompt": q["prompt"],
        "code": q.get("code"),
        "data": json.dumps(data, ensure_ascii=False),
        "answer": json.dumps(answer, ensure_ascii=False),
        "explanation": q.get("explain", ""),
        "topic": q.get("topic", ""),
    }


def seed_path(db):
    count = 0
    for u_pos, unit in enumerate(UNITS, start=1):
        unit_id = _upsert(db, "units", unit["slug"], {
            "kind": "path", "position": u_pos, "title": unit["title"],
            "description": unit["description"], "color": unit["color"],
            "guide": unit["guide"].strip(),
        })
        for l_pos, lesson in enumerate(unit["lessons"], start=1):
            lesson_slug = f"{unit['slug']}-{l_pos}"
            lesson_id = _upsert(db, "lessons", lesson_slug, {
                "unit_id": unit_id, "position": l_pos, "title": lesson["title"],
                "subtitle": "", "time_limit": None,
            })
            for q_pos, q in enumerate(lesson["questions"], start=1):
                q = {**q, "topic": unit["title"]}
                _upsert(db, "questions", f"{lesson_slug}-{q_pos}",
                        {"lesson_id": lesson_id, "position": q_pos, **_question_fields(q)})
                count += 1
    return count


def seed_exams(db, root, folders):
    count = 0
    for s_pos, exam_set in enumerate(find_exam_sets(root, folders), start=1):
        unit_slug = f"exam-{exam_set['slug']}"
        unit_id = _upsert(db, "units", unit_slug, {
            "kind": "exam", "position": s_pos, "title": exam_set["title"],
            "description": f"{len(exam_set['exams'])} đề thi thử",
            "color": SET_COLORS[(s_pos - 1) % len(SET_COLORS)], "guide": "",
        })
        for exam in exam_set["exams"]:
            lesson_slug = f"{unit_slug}-{exam['number']}"
            lesson_id = _upsert(db, "lessons", lesson_slug, {
                "unit_id": unit_id, "position": exam["number"],
                "title": f"Đề {exam['number']}", "subtitle": exam["context"],
                "time_limit": exam["time_limit"],
            })
            for q in exam["questions"]:
                fields = _question_fields({
                    "type": "mcq", "prompt": q["prompt"], "options": q["options"],
                    "answer": q["answer"], "explain": q["explanation"],
                    "topic": q["topic"] or exam_set["title"],
                })
                _upsert(db, "questions", f"{lesson_slug}-q{q['number']}",
                        {"lesson_id": lesson_id, "position": q["number"], **fields})
                count += 1
    return count


def init_schema(db):
    db.executescript((BASE_DIR / "schema.sql").read_text(encoding="utf-8"))


def seed_all(db, app):
    n_path = seed_path(db)
    n_exam = seed_exams(db, app.config["EXAM_ROOT"], app.config["EXAM_FOLDERS"])
    db.commit()
    return n_path, n_exam


def ensure_database(app):
    """Tạo schema và nạp câu hỏi khi chạy lần đầu."""
    Path(app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)
    db = connect(app.config["DATABASE"])
    try:
        init_schema(db)
        if db.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 0:
            seed_all(db, app)
    finally:
        db.close()


def init_app(app):
    app.teardown_appcontext(close_db)

    @app.cli.command("seed")
    def seed_command():
        """Nạp lại câu hỏi từ content.py và các thư mục đề (giữ nguyên tiến độ)."""
        db = get_db()
        init_schema(db)
        n_path, n_exam = seed_all(db, app)
        click.echo(f"Đã nạp {n_path} câu lộ trình và {n_exam} câu đề thi.")

    @app.cli.command("reset-db")
    @click.confirmation_option(prompt="Xóa toàn bộ dữ liệu (kể cả tài khoản)?")
    def reset_command():
        """Xóa database và tạo lại từ đầu."""
        close_db()
        Path(app.config["DATABASE"]).unlink(missing_ok=True)
        ensure_database(app)
        click.echo("Đã tạo lại database.")
