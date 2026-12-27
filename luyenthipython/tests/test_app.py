"""Test luồng chính: đăng ký, học bài, mất tim, luyện tập, thi thử."""
import contextlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
_tmp = tempfile.mkdtemp()
os.environ["DATABASE"] = os.path.join(_tmp, "import.db")

import app as app_module  # noqa: E402
from db import connect  # noqa: E402


def solution(row):
    """Đáp án đúng ở dạng client gửi lên (fill/arrange lấy phương án đầu tiên)."""
    ans = json.loads(row["answer"])
    return ans if row["type"] == "mcq" else ans[0]


class AppTest(unittest.TestCase):
    def setUp(self):
        fd, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        os.unlink(self.db_path)
        self.app = app_module.create_app({"TESTING": True, "DATABASE": self.db_path})
        self.client = self.app.test_client()
        r = self.client.post("/register", data={"username": "an_nguyen", "display_name": "An", "password": "secret1"})
        self.assertEqual(r.status_code, 302)

    def tearDown(self):
        try:
            os.unlink(self.db_path)
        except OSError:
            pass

    @contextlib.contextmanager
    def db(self):
        conn = connect(self.db_path)
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def first_lesson(self):
        with self.db() as db:
            return db.execute(
                """SELECT l.id FROM lessons l JOIN units u ON u.id = l.unit_id
                   WHERE u.kind = 'path' ORDER BY u.position, l.position LIMIT 2""").fetchall()

    def answer_all(self, run):
        with self.db() as db:
            for q in run["questions"]:
                row = db.execute("SELECT * FROM questions WHERE id = ?", (q["id"],)).fetchone()
                r = self.client.post(f"/api/runs/{run['run_id']}/check",
                                     json={"question_id": q["id"], "answer": solution(row)}).get_json()
                self.assertTrue(r["correct"], row["slug"])
                self.assertNotIn("answer", q)  # đáp án không được lộ ra client

    def test_pages_render(self):
        with self.db() as db:
            exam_id = db.execute(
                "SELECT l.id FROM lessons l JOIN units u ON u.id = l.unit_id WHERE u.kind = 'exam' LIMIT 1").fetchone()
        pages = ["/learn", "/exams", "/practice", "/leaderboard", "/leaderboard?scope=all", "/profile"]
        if exam_id:
            pages.append(f"/exam/{exam_id[0]}")
        for url in pages:
            with self.subTest(url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_lesson_flow_perfect(self):
        first, second = self.first_lesson()
        # Bài thứ 2 đang khóa
        self.assertEqual(self.client.post("/api/runs", json={"mode": "lesson", "lesson_id": second["id"]}).status_code, 403)
        run = self.client.post("/api/runs", json={"mode": "lesson", "lesson_id": first["id"]}).get_json()
        # Chưa xong thì không được kết thúc
        self.assertEqual(self.client.post(f"/api/runs/{run['run_id']}/finish").status_code, 400)
        self.answer_all(run)
        done = self.client.post(f"/api/runs/{run['run_id']}/finish").get_json()
        self.assertEqual(done["xp"], 15)
        self.assertTrue(done["perfect"])
        self.assertEqual(done["streak"], 1)
        # Bài thứ 2 đã mở khóa
        self.assertEqual(self.client.post("/api/runs", json={"mode": "lesson", "lesson_id": second["id"]}).status_code, 200)

    def test_wrong_answer_costs_heart_and_records_mistake(self):
        first, _ = self.first_lesson()
        run = self.client.post("/api/runs", json={"mode": "lesson", "lesson_id": first["id"]}).get_json()
        q = run["questions"][0]
        r = self.client.post(f"/api/runs/{run['run_id']}/check", json={"question_id": q["id"], "answer": None}).get_json()
        self.assertFalse(r["correct"])
        self.assertEqual(r["hearts"], 4)
        self.assertIn("text", r["solution"])
        with self.db() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM mistakes").fetchone()[0], 1)
        # Trả lời lại đúng, hoàn thành bài: không còn perfect
        self.answer_all(run)
        done = self.client.post(f"/api/runs/{run['run_id']}/finish").get_json()
        self.assertFalse(done["perfect"])
        self.assertEqual(done["xp"], 10)
        # Luyện tập ưu tiên câu sai, làm đúng thì xóa khỏi danh sách và hồi tim
        practice = self.client.post("/api/runs", json={"mode": "practice"}).get_json()
        self.assertIn(q["id"], [x["id"] for x in practice["questions"]])
        self.answer_all(practice)
        done = self.client.post(f"/api/runs/{practice['run_id']}/finish").get_json()
        self.assertEqual(done["hearts"], 5)
        with self.db() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM mistakes").fetchone()[0], 0)

    def test_out_of_hearts_blocks_lesson(self):
        with self.db() as db:
            db.execute("UPDATE users SET hearts = 0, hearts_updated_at = strftime('%s', 'now')")
        first, _ = self.first_lesson()
        r = self.client.post("/api/runs", json={"mode": "lesson", "lesson_id": first["id"]})
        self.assertEqual(r.status_code, 403)
        self.assertEqual(r.get_json()["error"], "no_hearts")

    def test_exam_submit(self):
        with self.db() as db:
            row = db.execute(
                "SELECT l.id FROM lessons l JOIN units u ON u.id = l.unit_id WHERE u.kind = 'exam' LIMIT 1").fetchone()
        if row is None:
            self.skipTest("không có thư mục đề thi")
        run = self.client.post("/api/runs", json={"mode": "exam", "lesson_id": row["id"]}).get_json()
        self.assertTrue(run["time_limit"])
        with self.db() as db:
            answers = {}
            for i, q in enumerate(run["questions"]):
                correct = json.loads(db.execute("SELECT answer FROM questions WHERE id = ?", (q["id"],)).fetchone()[0])
                answers[str(q["id"])] = correct if i % 2 == 0 else (correct + 1) % len(q["options"])
        r = self.client.post(f"/api/runs/{run['run_id']}/submit", json={"answers": answers}).get_json()
        expected = (len(run["questions"]) + 1) // 2
        self.assertEqual(r["score"], expected)
        self.assertEqual(r["xp"], expected)
        self.assertEqual(len(r["review"]), len(run["questions"]))
        # Nộp lần hai bị từ chối
        self.assertEqual(self.client.post(f"/api/runs/{run['run_id']}/submit", json={"answers": {}}).status_code, 409)

    def test_requires_login(self):
        anon = self.app.test_client()
        self.assertEqual(anon.get("/learn").status_code, 302)
        self.assertEqual(anon.post("/api/runs", json={"mode": "practice"}).status_code, 401)


if __name__ == "__main__":
    unittest.main()
