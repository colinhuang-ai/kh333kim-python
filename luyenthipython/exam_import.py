"""Đọc các bộ đề thi markdown (de-1.md ... de-N.md + dap-an.md) thành dữ liệu câu hỏi.

Hỗ trợ hai định dạng giải thích trong dap-an.md:
  | 1 | **D** | Chủ đề | Giải thích |        (INFO1110)
  **Q1 – B.** Giải thích                      (DATA1002)
Chỉ lấy câu trắc nghiệm (có các lựa chọn **A** ... **D**), bỏ qua câu tự luận.
"""
import re
from pathlib import Path

Q_HEAD = re.compile(r"^###\s+Question\s+(\d+)")
OPTION = re.compile(r"^\*\*([A-F])\*\*\s*(.*)$")
SECTION = re.compile(r"^##\s+Đề\s+(\d+)\s*[–-]\s*(.+?)\s*$")
TABLE_ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*\*\*([A-F])\*\*\s*\|\s*(.*?)\s*\|\s*(.*)\|\s*$")
BOLD_ROW = re.compile(r"^\*\*Q(\d+)\s*[–-]\s*([A-F])\.\*\*\s*(.*)$")
QUICK_ROW = re.compile(r"^\|\s*(\d+)\s*\|((?:\s*[A-F]\s*\|)+)\s*$")
TIME = re.compile(r"Suggested time:\s*(\d+)\s*minutes", re.I)

# Màu cho từng bộ đề trên trang Thi thử
SET_COLORS = ["#1cb0f6", "#ce82ff", "#ff9600", "#00cd9c", "#ff4b4b"]


def _parse_exam_file(text):
    lines = text.splitlines()
    title = next((l[2:].strip() for l in lines if l.startswith("# ")), "Đề thi")
    context = ""
    for l in lines[:10]:
        m = re.match(r"^\*(?!\*)(.+?)\*$", l.strip())
        if m:
            context = m.group(1).replace("Chủ đề ngữ cảnh:", "").strip()
            break
    tm = TIME.search(text)
    minutes = int(tm.group(1)) if tm else None

    blocks, cur = {}, None
    for line in lines:
        m = Q_HEAD.match(line)
        if m:
            cur = int(m.group(1))
            blocks[cur] = []
        elif cur is not None:
            blocks[cur].append(line)

    questions = []
    for number, body in blocks.items():
        prompt, options, current, in_fence = [], [], None, False
        for line in body:
            stripped = line.strip()
            if not in_fence:
                if stripped == "---" or stripped.startswith("## "):
                    break
                m = OPTION.match(line)
                if m:
                    current = [m.group(2)] if m.group(2) else []
                    options.append(current)
                    continue
            if stripped.startswith("```"):
                in_fence = not in_fence
            (current if current is not None else prompt).append(line)
        if len(options) < 2:
            continue  # câu tự luận
        questions.append({
            "number": number,
            "prompt": "\n".join(prompt).strip(),
            "options": ["\n".join(o).strip() for o in options],
        })
    return {"title": title, "context": context, "minutes": minutes, "questions": questions}


def _parse_answer_key(text):
    """Trả về {số đề: {số câu: (chữ cái, chủ đề, giải thích)}} và tên ngữ cảnh từng đề."""
    quick, detail, names = {}, {}, {}
    exam_no = None
    for line in text.splitlines():
        m = SECTION.match(line)
        if m:
            exam_no = int(m.group(1))
            names[exam_no] = m.group(2)
            detail.setdefault(exam_no, {})
            continue
        if exam_no is None:
            m = QUICK_ROW.match(line)
            if m:
                letters = [c.strip() for c in m.group(2).split("|") if c.strip()]
                for i, letter in enumerate(letters, start=1):
                    quick.setdefault(i, {})[int(m.group(1))] = letter
            continue
        m = TABLE_ROW.match(line)
        if m:
            detail[exam_no][int(m.group(1))] = (m.group(2), m.group(3).strip(), m.group(4).strip())
            continue
        m = BOLD_ROW.match(line)
        if m and int(m.group(1)) not in detail[exam_no]:
            detail[exam_no][int(m.group(1))] = (m.group(2), "", m.group(3).strip())

    result = {}
    for no in set(quick) | set(detail):
        merged = {}
        for q, letter in quick.get(no, {}).items():
            merged[q] = (letter, "", "")
        for q, info in detail.get(no, {}).items():
            merged[q] = info
        result[no] = merged
    return result, names


def parse_exam_folder(folder):
    """Đọc một thư mục đề. Trả về None nếu thư mục không đúng định dạng."""
    folder = Path(folder)
    key_file = folder / "dap-an.md"
    exam_files = sorted(folder.glob("de-*.md"), key=lambda p: int(re.sub(r"\D", "", p.stem) or 0))
    if not key_file.exists() or not exam_files:
        return None
    answers, names = _parse_answer_key(key_file.read_text(encoding="utf-8"))

    exams = []
    for path in exam_files:
        no = int(re.sub(r"\D", "", path.stem))
        exam = _parse_exam_file(path.read_text(encoding="utf-8"))
        key = answers.get(no, {})
        questions = []
        for q in exam["questions"]:
            if q["number"] not in key:
                continue
            letter, topic, explanation = key[q["number"]]
            idx = ord(letter) - ord("A")
            if idx >= len(q["options"]):
                continue
            questions.append({**q, "answer": idx, "topic": topic, "explanation": explanation})
        if not questions:
            continue
        minutes = exam["minutes"] or max(10, 2 * len(questions))
        exams.append({
            "number": no,
            "title": exam["title"],
            "context": names.get(no) or exam["context"],
            "time_limit": minutes * 60,
            "questions": questions,
        })
    if not exams:
        return None
    set_title = re.split(r"\s*[–-]\s*Practice Exam", exams[0]["title"])[0].strip()
    return {"slug": folder.name, "title": set_title, "exams": exams}


def find_exam_sets(root, folders=None):
    root = Path(root)
    candidates = [root / f for f in folders] if folders else sorted(p for p in root.iterdir() if p.is_dir())
    sets = []
    for folder in candidates:
        if folder.is_dir():
            parsed = parse_exam_folder(folder)
            if parsed:
                sets.append(parsed)
    return sets


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    base =Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    for s in find_exam_sets(base):
        print(f"{s['slug']}: {s['title']}")
        for e in s["exams"]:
            print(f"  Đề {e['number']} ({e['context']}): {len(e['questions'])} câu, {e['time_limit'] // 60} phút")
