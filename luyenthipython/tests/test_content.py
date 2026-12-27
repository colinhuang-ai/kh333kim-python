"""Kiểm chứng ngân hàng câu hỏi bằng cách chạy thật các đoạn code.

Chạy: python -m unittest discover -s tests
"""
import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from content import UNITS  # noqa: E402


def run(code):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code, "<question>", "exec"), {})
    return "\n".join(line.rstrip() for line in buf.getvalue().strip().splitlines())


def inline_code(option):
    option = option.strip()
    if option.startswith("`") and option.endswith("`") and option.count("`") == 2:
        return option[1:-1]
    return None


def all_questions():
    for unit in UNITS:
        for li, lesson in enumerate(unit["lessons"], 1):
            for qi, q in enumerate(lesson["questions"], 1):
                yield f"{unit['slug']}-{li}-{qi}", q


class ContentTest(unittest.TestCase):
    def test_structure(self):
        slugs = [u["slug"] for u in UNITS]
        self.assertEqual(len(slugs), len(set(slugs)), "slug chương bị trùng")
        for name, q in all_questions():
            with self.subTest(name):
                self.assertIn(q["type"], {"mcq", "fill", "arrange"})
                self.assertTrue(q["prompt"].strip())
                if q["type"] == "mcq":
                    self.assertGreaterEqual(len(q["options"]), 2)
                    self.assertTrue(0 <= q["answer"] < len(q["options"]))
                    self.assertEqual(len(q["options"]), len(set(q["options"])), "lựa chọn bị trùng")
                elif q["type"] == "fill":
                    self.assertEqual(q["code"].count("____"), 1)
                    self.assertTrue(q["answers"])
                else:
                    self.assertGreaterEqual(len(q["answer"]), 2)
                    for alt in q["alts"]:
                        self.assertEqual(sorted(alt), sorted(q["answer"]))

    def test_output_questions(self):
        """Đáp án đúng phải khớp output thật, và không có lựa chọn sai nào cũng khớp."""
        for name, q in all_questions():
            if q["type"] != "mcq" or not q.get("out"):
                continue
            with self.subTest(name):
                expected = inline_code(q["options"][q["answer"]])
                self.assertIsNotNone(expected, "đáp án của câu out=True phải là một đoạn `code`")
                actual = run(q["code"])
                self.assertEqual(actual, expected)
                for i, opt in enumerate(q["options"]):
                    if i != q["answer"]:
                        self.assertNotEqual(inline_code(opt), actual)

    def test_fill_expectations(self):
        for name, q in all_questions():
            if q["type"] != "fill":
                continue
            with self.subTest(name):
                code = q["code"].replace("____", q["answers"][0])
                if q.get("expect") is None:
                    compile(code, "<question>", "exec")
                else:
                    self.assertEqual(run(code), q["expect"])


if __name__ == "__main__":
    unittest.main()
