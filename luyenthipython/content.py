"""Ngân hàng câu hỏi cho lộ trình học (path).

Mỗi chương (unit) gồm nhiều bài (lesson), mỗi bài gồm nhiều câu hỏi.
Có 3 dạng câu hỏi, tạo bằng các hàm trợ giúp bên dưới:

- mcq(...)      Trắc nghiệm một đáp án. Đặt out=True nếu đáp án đúng chính là
                output của `code` -> tests/test_content.py sẽ chạy thử để kiểm chứng.
- fill(...)     Điền vào chỗ trống. `code` chứa đúng một "____".
                `expect` (nếu có) là output mong đợi sau khi điền đáp án đầu tiên.
- arrange(...)  Sắp xếp các mảnh code (giống "word bank" của Duolingo).
                lines=True -> mỗi mảnh là một dòng code (giữ nguyên thụt lề).

Sau khi sửa file này, chạy `flask --app app seed` để cập nhật database
(câu hỏi được nhận diện theo slug nên tiến độ của người học không bị mất).
"""


def mcq(prompt, options, answer, explain="", code=None, out=False):
    return {"type": "mcq", "prompt": prompt, "code": code, "options": options,
            "answer": answer, "explain": explain, "out": out}


def fill(prompt, code, answers, explain="", expect=None):
    return {"type": "fill", "prompt": prompt, "code": code, "answers": answers,
            "explain": explain, "expect": expect}


def arrange(prompt, answer, distractors=(), explain="", lines=False, alts=()):
    return {"type": "arrange", "prompt": prompt, "answer": list(answer),
            "alts": [list(a) for a in alts], "distractors": list(distractors),
            "explain": explain, "lines": lines}


OUT = "Đoạn code sau in ra gì?"

UNITS = [
    # ------------------------------------------------------------------ 1
    {
        "slug": "bien-kieu",
        "title": "Biến & kiểu dữ liệu",
        "description": "Gán biến, print, int/float/str/bool, ép kiểu",
        "color": "#58cc02",
        "guide": """
**Biến** là cái tên trỏ tới một giá trị. Gán bằng dấu `=`, có thể gán lại bất cứ lúc nào.

```python
x = 5
x = x + 3   # x bây giờ là 8
```

**Quy tắc đặt tên:** chỉ gồm chữ, số, dấu `_`; không bắt đầu bằng số; không trùng từ khóa (`class`, `if`, `for`...). Python **phân biệt hoa thường**.

**4 kiểu cơ bản:** `int` (5), `float` (3.0), `str` ("hi"), `bool` (True/False). Dùng `type(x)` để xem kiểu.

**Ép kiểu:** `int("25")` → 25, `float("3.5")` → 3.5, `str(10)` → "10". `int(7.9)` **cắt bỏ** phần thập phân → 7. `int("3.5")` gây **ValueError**.

**Mẹo thi:** `input()` luôn trả về `str`, phải ép kiểu trước khi tính toán.
""",
        "lessons": [
            {
                "title": "Biến và print",
                "questions": [
                    mcq(OUT, ["`5`", "`8`", "`x + 3`", "`53`"], 1,
                        "`x` được gán lại thành 5 + 3 = 8 trước khi in.",
                        code="x = 5\nx = x + 3\nprint(x)", out=True),
                    mcq("Tên biến nào **hợp lệ** trong Python?",
                        ["`2nd_place`", "`my-name`", "`_total`", "`class`"], 2,
                        "Tên biến không được bắt đầu bằng số, không chứa dấu `-` và không trùng từ khóa như `class`. `_total` hợp lệ."),
                    arrange("Gán giá trị 10 cho biến `score`",
                            ["score", "=", "10"], ["==", ":"],
                            "Dấu `=` dùng để gán; `==` dùng để so sánh."),
                    fill("Điền vào chỗ trống để in ra chữ Hello",
                         "print(____)", ['"Hello"'],
                         "Chuỗi phải nằm trong cặp nháy đơn hoặc nháy kép.", expect="Hello"),
                    mcq(OUT, ["`7 7`", "`3 3`", "`7 3`", "`3 7`"], 2,
                        "`b = a` lấy giá trị 3 tại thời điểm đó. Gán lại `a = 7` không làm thay đổi `b`.",
                        code="a = 3\nb = a\na = 7\nprint(a, b)", out=True),
                    mcq(OUT, ["`Py thon`", "`Python`", "`Py+thon`", "Lỗi"], 1,
                        "Toán tử `+` giữa hai chuỗi sẽ nối chúng lại, không thêm khoảng trắng.",
                        code='print("Py" + "thon")', out=True),
                ],
            },
            {
                "title": "Kiểu dữ liệu & ép kiểu",
                "questions": [
                    mcq("Giá trị `3.0` có kiểu dữ liệu gì?",
                        ["`int`", "`float`", "`str`", "`bool`"], 1,
                        "Có dấu chấm thập phân nên là `float`, dù phần thập phân bằng 0."),
                    mcq(OUT, ["`<class 'int'>`", "`<class 'str'>`", "`<class 'float'>`", "`42`"], 1,
                        '`"42"` nằm trong nháy kép nên là chuỗi (`str`).',
                        code='print(type("42"))', out=True),
                    fill('Ép chuỗi "25" thành số nguyên',
                         'age = ____("25")\nprint(age + 1)', ["int"],
                         '`int("25")` cho số nguyên 25, cộng 1 được 26.', expect="26"),
                    mcq(OUT, ["`8`", "`7`", "`7.9`", "Lỗi"], 1,
                        "`int()` cắt bỏ phần thập phân, **không** làm tròn.",
                        code="print(int(7.9))", out=True),
                    mcq("Biểu thức nào gây **lỗi**?",
                        ['`int("12")`', '`float("3.5")`', '`int("3.5")`', "`str(10)`"], 2,
                        '`int()` không đọc được chuỗi có dấu chấm thập phân → ValueError. Muốn vậy phải dùng `int(float("3.5"))`.'),
                    mcq(OUT, ["`15`", "`555`", "`5 5 5`", "Lỗi"], 1,
                        "Nhân chuỗi với số nguyên sẽ lặp lại chuỗi đó.",
                        code='print("5" * 3)', out=True),
                    arrange("Chuyển chuỗi `s` thành số thực và lưu vào biến `x`",
                            ["x", "=", "float", "(", "s", ")"], ["int", "str"],
                            "`float(s)` chuyển chuỗi thành số thực."),
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 2
    {
        "slug": "toan-tu",
        "title": "Toán tử",
        "description": "Số học, so sánh, logic và thứ tự ưu tiên",
        "color": "#1cb0f6",
        "guide": """
**Số học:** `+ - * /` (`/` luôn trả về float), `//` chia lấy phần nguyên, `%` chia lấy dư, `**` lũy thừa.

```python
17 // 5   # 3
17 % 5    # 2
10 / 2    # 5.0
```

**Thứ tự ưu tiên:** `**` → `* / // %` → `+ -` → so sánh → `not` → `and` → `or`. Riêng `**` tính **từ phải sang trái**: `2 ** 3 ** 2` = `2 ** 9` = 512.

**So sánh:** `== != < > <= >=`. Có thể viết chuỗi so sánh: `10 < x <= 15`.

**Logic:** `and`, `or`, `not`. Python **đánh giá ngắn mạch**: `True or ...` không cần xét vế sau.

**Mẹo thi:** `True` được tính là 1, `False` là 0 khi làm phép toán.
""",
        "lessons": [
            {
                "title": "Phép toán số học",
                "questions": [
                    mcq(OUT, ["`3 2`", "`3.4 2`", "`2 3`", "`3 3`"], 0,
                        "`17 // 5` = 3 (phần nguyên), `17 % 5` = 2 (phần dư).",
                        code="print(17 // 5, 17 % 5)", out=True),
                    mcq(OUT, ["`64`", "`512`", "`36`", "`18`"], 1,
                        "`**` tính từ phải sang trái: `3 ** 2` = 9 trước, rồi `2 ** 9` = 512.",
                        code="print(2 ** 3 ** 2)", out=True),
                    mcq(OUT, ["`5`", "`5.0`", "`5.00`", "Lỗi"], 1,
                        "Phép chia `/` luôn trả về `float`.",
                        code="print(10 / 2)", out=True),
                    fill("Điền toán tử để in ra phần dư khi chia `n` cho 2",
                         "n = 7\nprint(n ____ 2)", ["%"],
                         "`%` là phép chia lấy dư: 7 % 2 = 1.", expect="1"),
                    mcq(OUT, ["`20`", "`14`", "`24`", "`9`"], 1,
                        "Nhân trước, cộng sau: 3 * 4 = 12, rồi 2 + 12 = 14.",
                        code="print(2 + 3 * 4)", out=True),
                    arrange("Viết biểu thức tính trung bình cộng của `a` và `b`",
                            ["(", "a", "+", "b", ")", "/", "2"], ["//"],
                            "Cần ngoặc để cộng trước rồi mới chia. `a + b / 2` chỉ chia `b`.",
                            alts=[["(", "b", "+", "a", ")", "/", "2"]]),
                ],
            },
            {
                "title": "So sánh & logic",
                "questions": [
                    mcq(OUT, ["`True`", "`False`", "`None`", "Lỗi"], 1,
                        "`2 > 4` là False, nên `True and False` → False.",
                        code="print(5 > 3 and 2 > 4)", out=True),
                    mcq(OUT, ["`True`", "`False`", "`0`", "Lỗi"], 0,
                        "`==` được ưu tiên hơn `not`: `not (0 == 1)` → `not False` → True.",
                        code="print(not 0 == 1)", out=True),
                    mcq("Toán tử nào kiểm tra hai giá trị **bằng nhau**?",
                        ["`=`", "`==`", "`===`", "`!=`"], 1,
                        "`=` là phép gán, `!=` là khác nhau. Python không có `===`."),
                    mcq(OUT, ["`True`", "`False`", "Lỗi", "`15`"], 0,
                        "Python cho phép viết chuỗi so sánh: `10 < 15` và `15 <= 15` đều đúng.",
                        code="x = 15\nprint(10 < x <= 15)", out=True),
                    fill("Điền toán tử để biểu thức đúng khi `x` **khác** 0",
                         "x = 4\nprint(x ____ 0)", ["!="],
                         "`!=` nghĩa là khác nhau.", expect="True"),
                    mcq(OUT, ["`2`", "`True`", "`TrueTrue`", "Lỗi"], 0,
                        "Khi tính toán, `True` có giá trị là 1, nên kết quả là 1 + 1 = 2.",
                        code="print(True + True)", out=True),
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 3
    {
        "slug": "chuoi",
        "title": "Chuỗi (String)",
        "description": "Chỉ số, cắt chuỗi, phương thức và f-string",
        "color": "#ce82ff",
        "guide": """
**Chỉ số** bắt đầu từ 0; chỉ số âm đếm từ cuối (`s[-1]` là ký tự cuối).

**Cắt chuỗi** `s[start:stop:step]`: lấy từ `start` đến **trước** `stop`.

```python
s = "Python"
s[1:4]    # 'yth'
s[:3]     # 'Pyt'
s[::-1]   # 'nohtyP' (đảo ngược)
```

**Chuỗi bất biến:** `s[0] = "J"` gây **TypeError**. Muốn đổi phải tạo chuỗi mới.

**Phương thức hay dùng:** `upper() lower() strip() split() join() replace() find() count() startswith()`.

**f-string:** `f"{name} có {age + 1} tuổi"`, định dạng số: `f"{x:.2f}"` (2 chữ số thập phân).
""",
        "lessons": [
            {
                "title": "Chỉ số & cắt chuỗi",
                "questions": [
                    mcq(OUT, ["`P n`", "`P o`", "`y n`", "`p N`"], 0,
                        "`s[0]` là ký tự đầu 'P', `s[-1]` là ký tự cuối 'n'.",
                        code='s = "Python"\nprint(s[0], s[-1])', out=True),
                    mcq(OUT, ["`yth`", "`ytho`", "`Pyt`", "`pyth`"], 0,
                        "Lấy chỉ số 1, 2, 3 (dừng **trước** 4): y, t, h.",
                        code='s = "Python"\nprint(s[1:4])', out=True),
                    mcq(OUT, ["`10`", "`11`", "`2`", "`12`"], 1,
                        "Dấu cách cũng là một ký tự: 5 + 1 + 5 = 11.",
                        code='print(len("hello world"))', out=True),
                    mcq(OUT, ["`abcdef`", "`fedcba`", "`f`", "Lỗi"], 1,
                        "Bước `-1` duyệt từ cuối về đầu nên chuỗi bị đảo ngược.",
                        code='s = "abcdef"\nprint(s[::-1])', out=True),
                    fill("Điền vào chỗ trống để lấy 3 ký tự đầu tiên",
                         's = "banana"\nprint(s[____])', [":3", "0:3"],
                         "`s[:3]` lấy chỉ số 0, 1, 2.", expect="ban"),
                    mcq('Chạy `s = "cat"` rồi `s[0] = "b"` thì điều gì xảy ra?',
                        ['`s` trở thành `"bat"`', "Lỗi TypeError vì chuỗi là bất biến",
                         '`s` trở thành `"bcat"`', "Không có gì xảy ra"], 1,
                        'Chuỗi không thể sửa tại chỗ. Muốn đổi phải tạo chuỗi mới: `s = "b" + s[1:]`.'),
                ],
            },
            {
                "title": "Phương thức & f-string",
                "questions": [
                    mcq(OUT, ["`HELLO`", "`hello`", "`Hello`", "`HELLO()`"], 0,
                        "`upper()` chuyển mọi ký tự sang chữ hoa.",
                        code='print("Hello".upper())', out=True),
                    mcq(OUT, ["`['a', 'b', 'c']`", "`['a,b,c']`", "`a b c`", "`('a', 'b', 'c')`"], 0,
                        "`split(',')` tách chuỗi tại mỗi dấu phẩy và trả về một **list**.",
                        code='print("a,b,c".split(","))', out=True),
                    mcq(OUT, ["`An is 21`", "`{name} is {age + 1}`", "`An is 201`", "`An is age + 1`"], 0,
                        "Trong f-string, biểu thức trong `{}` được tính: `age + 1` = 21.",
                        code='name = "An"\nage = 20\nprint(f"{name} is {age + 1}")', out=True),
                    fill("Điền tên phương thức để bỏ khoảng trắng ở hai đầu chuỗi",
                         's = "  hi  "\nprint(s.____())', ["strip"],
                         "`strip()` bỏ khoảng trắng (và ký tự xuống dòng) ở hai đầu.", expect="hi"),
                    mcq(OUT, ["`2026-11-22`", "`-2026-11-22`", "`['2026', '11', '22']`", "`20261122`"], 0,
                        "`'-'.join(list)` ghép các phần tử, đặt `-` **giữa** chúng.",
                        code='print("-".join(["2026", "11", "22"]))', out=True),
                    mcq(OUT, ["`3.14`", "`3.1`", "`3.14159`", "`3.15`"], 0,
                        "`:.2f` định dạng số thực với 2 chữ số sau dấu chấm.",
                        code='price = 3.14159\nprint(f"{price:.2f}")', out=True),
                    arrange('Viết điều kiện kiểm tra chuỗi `s` có chứa "py" hay không',
                            ['"py"', "in", "s"], ["has", "contains", "=="],
                            "Toán tử `in` kiểm tra chuỗi con: `\"py\" in s`."),
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 4
    {
        "slug": "dieu-kien",
        "title": "Câu lệnh điều kiện",
        "description": "if, elif, else và điều kiện lồng nhau",
        "color": "#ff9600",
        "guide": """
```python
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"
```

- Cuối dòng `if/elif/else` **bắt buộc** có dấu `:`; thân lệnh phải **thụt lề** (4 dấu cách).
- `elif` chỉ chạy nhánh **đầu tiên** đúng, các nhánh sau bị bỏ qua. Vì vậy thứ tự điều kiện rất quan trọng.
- Giá trị "falsy": `0`, `0.0`, `""`, `[]`, `{}`, `None`, `False`. Mọi giá trị khác là "truthy".

**Mẹo thi:** với dạng câu hỏi "điều kiện nào đúng", hãy thử các **giá trị biên** (ví dụ đúng 18 tuổi, đúng 50 điểm).
""",
        "lessons": [
            {
                "title": "if / else",
                "questions": [
                    mcq(OUT, ["`chẵn`", "`lẻ`", "`chẵn lẻ`", "Không in gì"], 1,
                        "7 % 2 = 1, khác 0, nên chạy nhánh `else`.",
                        code='x = 7\nif x % 2 == 0:\n    print("chẵn")\nelse:\n    print("lẻ")', out=True),
                    mcq("Cuối dòng lệnh `if` bắt buộc phải có ký tự nào?",
                        ["Dấu chấm phẩy `;`", "Dấu hai chấm `:`", "Dấu ngoặc `{`", "Không cần gì"], 1,
                        "Python dùng `:` và thụt lề để đánh dấu khối lệnh, không dùng `{}`."),
                    arrange('Sắp xếp để in "Đậu" nếu `score >= 5`, ngược lại in "Rớt"',
                            ["if score >= 5:", '    print("Đậu")', "else:", '    print("Rớt")'],
                            ["if score => 5:"],
                            "`=>` không phải toán tử của Python; phải viết `>=`.", lines=True),
                    fill('Điền toán tử để in "âm" khi `n` nhỏ hơn 0',
                         'n = -3\nif n ____ 0:\n    print("âm")', ["<"],
                         "-3 < 0 là đúng.", expect="âm"),
                    mcq(OUT, ["`A`", "`B`", "`0`", "Lỗi"], 1,
                        "Số 0 được coi là False (falsy) nên chạy nhánh `else`.",
                        code='x = 0\nif x:\n    print("A")\nelse:\n    print("B")', out=True),
                    mcq(OUT, ["`5`", "`10`", "`6`", "`3`"], 1,
                        "5 > 3 đúng nên `a` được nhân đôi thành 10.",
                        code="a = 5\nif a > 3:\n    a = a * 2\nprint(a)", out=True),
                ],
            },
            {
                "title": "elif & điều kiện lồng",
                "questions": [
                    mcq(OUT, ["`Ấm`", "`Nóng`", "`Ấm` và `Nóng`", "`Lạnh`"], 0,
                        "`elif` chỉ chạy nhánh **đầu tiên** đúng. 25 >= 20 đúng trước nên nhánh `>= 25` không bao giờ được xét.",
                        code='t = 25\nif t >= 20:\n    print("Ấm")\nelif t >= 25:\n    print("Nóng")\nelse:\n    print("Lạnh")', out=True),
                    mcq(OUT, ["`A`", "`B`", "`C`", "`F`"], 1,
                        "85 không >= 90, nhưng >= 80 nên grade = \"B\".",
                        code='score = 85\nif score >= 90:\n    grade = "A"\nelif score >= 80:\n    grade = "B"\nelif score >= 70:\n    grade = "C"\nelse:\n    grade = "F"\nprint(grade)', out=True),
                    mcq("Một câu lệnh `if` được phép có bao nhiêu nhánh `elif`?",
                        ["Tối đa 1", "Tối đa 3", "Bao nhiêu cũng được", "Không được dùng chung với `else`"], 2,
                        "Không giới hạn số nhánh `elif`; `else` (nếu có) phải đứng cuối cùng."),
                    mcq(OUT, ["`Vé thường`", "`Vé giảm giá`", "`Vé trẻ em`", "Không in gì"], 1,
                        "16 < 18 nên vào `else`, sau đó `member` là True nên in \"Vé giảm giá\".",
                        code='age = 16\nmember = True\nif age >= 18:\n    print("Vé thường")\nelse:\n    if member:\n        print("Vé giảm giá")\n    else:\n        print("Vé trẻ em")', out=True),
                    fill("Điền từ khóa còn thiếu",
                         'x = 0\nif x > 0:\n    print("dương")\n____ x == 0:\n    print("bằng 0")\nelse:\n    print("âm")',
                         ["elif"], "`elif` = else + if, dùng cho điều kiện tiếp theo.", expect="bằng 0"),
                    mcq(OUT, ["`OK`", "ZeroDivisionError", "Không in gì", "`True`"], 0,
                        "Đánh giá ngắn mạch: `x > 2` đã đúng nên `or` không tính vế `x / 0`, vì vậy không có lỗi.",
                        code='x = 5\nif x > 2 or x / 0 > 1:\n    print("OK")', out=True),
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 5
    {
        "slug": "vong-lap",
        "title": "Vòng lặp",
        "description": "for, range, while, break và continue",
        "color": "#00cd9c",
        "guide": """
**range(start, stop, step)**: sinh dãy từ `start` đến **trước** `stop`.

```python
range(5)          # 0 1 2 3 4
range(2, 10, 3)   # 2 5 8
range(5, 0, -1)   # 5 4 3 2 1
```

**for** duyệt qua từng phần tử của chuỗi, list, dict, range...

**while** lặp khi điều kiện còn đúng. Nhớ cập nhật biến điều kiện, nếu không sẽ **lặp vô hạn**.

- `break`: thoát vòng lặp ngay lập tức.
- `continue`: bỏ qua phần còn lại, chuyển sang lần lặp kế tiếp.

**Mẹo thi:** lập bảng giá trị của biến qua từng vòng (trace table) để không bị sót.
""",
        "lessons": [
            {
                "title": "for & range",
                "questions": [
                    mcq(OUT, ["`0 1 2`", "`1 2 3`", "`0 1 2 3`", "`3`"], 0,
                        "`range(3)` sinh 0, 1, 2 (không gồm 3).",
                        code='for i in range(3):\n    print(i, end=" ")', out=True),
                    mcq(OUT, ["`[2, 5, 8]`", "`[2, 5, 8, 11]`", "`[3, 6, 9]`", "`[2, 4, 6, 8]`"], 0,
                        "Bắt đầu từ 2, mỗi lần cộng 3, dừng trước 10.",
                        code="print(list(range(2, 10, 3)))", out=True),
                    mcq(OUT, ["`4`", "`10`", "`24`", "`1234`"], 1,
                        "Cộng dồn: 1 + 2 + 3 + 4 = 10.",
                        code="total = 0\nfor n in [1, 2, 3, 4]:\n    total += n\nprint(total)", out=True),
                    fill("Điền số để in các số từ 1 đến 5",
                         "for i in range(1, ____):\n    print(i)", ["6"],
                         "`stop` không được lấy nên phải là 6.", expect="1\n2\n3\n4\n5"),
                    mcq("`range(5, 0, -1)` sinh ra dãy nào?",
                        ["`5, 4, 3, 2, 1`", "`5, 4, 3, 2, 1, 0`", "`4, 3, 2, 1, 0`", "Dãy rỗng"], 0,
                        "Đếm lùi từ 5, dừng **trước** 0."),
                    arrange("Sắp xếp để in từng ký tự của chuỗi `word`",
                            ["for ch in word:", "    print(ch)"],
                            ["for ch in range(word):", "print(ch)"],
                            "Duyệt trực tiếp chuỗi; thân vòng lặp phải được thụt lề.", lines=True),
                ],
            },
            {
                "title": "while, break, continue",
                "questions": [
                    mcq(OUT, ["`16`", "`32`", "`20`", "`64`"], 1,
                        "n: 1 → 2 → 4 → 8 → 16 → 32. Khi n = 32 thì điều kiện `n < 20` sai nên dừng.",
                        code="n = 1\nwhile n < 20:\n    n = n * 2\nprint(n)", out=True),
                    mcq(OUT, ["`0123`", "`01234`", "`4`", "`012356789`"], 0,
                        "Khi i = 4 thì `break` thoát vòng lặp **trước** lệnh print.",
                        code='for i in range(10):\n    if i == 4:\n        break\n    print(i, end="")', out=True),
                    mcq(OUT, ["`1 3`", "`0 2 4`", "`0 1 2 3 4`", "`1 3 5`"], 0,
                        "Số chẵn bị `continue` bỏ qua, chỉ in số lẻ 1 và 3.",
                        code='for i in range(5):\n    if i % 2 == 0:\n        continue\n    print(i, end=" ")', out=True),
                    mcq("Đoạn code sau có vấn đề gì?",
                        ["In các số từ 0 đến 4", "Lặp vô hạn vì `i` không bao giờ tăng",
                         "Lỗi cú pháp", "Không in gì"], 1,
                        "Thiếu `i += 1` nên `i < 5` luôn đúng.",
                        code="i = 0\nwhile i < 5:\n    print(i)"),
                    fill("Điền từ khóa để thoát vòng lặp ngay lập tức",
                         'while True:\n    cmd = "quit"\n    if cmd == "quit":\n        ____\nprint("Tạm biệt")',
                         ["break"], "`break` thoát khỏi vòng lặp gần nhất.", expect="Tạm biệt"),
                    mcq(OUT, ["`2`", "`3`", "`6`", "`1`"], 1,
                        "Chữ \"banana\" có 3 chữ a.",
                        code='count = 0\nfor ch in "banana":\n    if ch == "a":\n        count += 1\nprint(count)', out=True),
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 6
    {
        "slug": "list-tuple",
        "title": "List & Tuple",
        "description": "Thêm, xóa, cắt, sắp xếp, alias và list comprehension",
        "color": "#ff86d0",
        "guide": """
```python
nums = [10, 20, 30]
nums.append(40)     # thêm vào cuối
nums.insert(0, 5)   # chèn vào vị trí 0
nums.pop()          # xóa và trả về phần tử cuối
nums.remove(20)     # xóa phần tử có giá trị 20
```

- `a.sort()` sắp xếp **tại chỗ** và trả về `None`; `sorted(a)` trả về **list mới**.
- `b = a` chỉ tạo thêm một tên gọi (**alias**) cho cùng list đó; `b = a[:]` hoặc `a.copy()` mới tạo bản sao.
- Hàm tiện dụng: `len() sum() max() min()`.
- **List comprehension:** `[x * x for x in nums if x > 0]`.
- **Tuple** `(1, 2, 3)` giống list nhưng **không thể sửa** sau khi tạo.
""",
        "lessons": [
            {
                "title": "List cơ bản",
                "questions": [
                    mcq(OUT, ["`3`", "`4`", "`40`", "`[10, 20, 30, 40]`"], 1,
                        "`append` thêm một phần tử nên list có 4 phần tử.",
                        code="nums = [10, 20, 30]\nnums.append(40)\nprint(len(nums))", out=True),
                    mcq(OUT, ["`[2, 3]`", "`[1, 2, 3]`", "`[2, 3, 4]`", "`[1, 2]`"], 0,
                        "Lấy chỉ số 1 và 2 (dừng trước 3).",
                        code="a = [1, 2, 3, 4, 5]\nprint(a[1:3])", out=True),
                    mcq(OUT, ["`[1, 2, 3]`", "`[3, 2, 1]`", "`None`", "`[3, 1, 2]`"], 0,
                        "`sort()` sắp xếp tăng dần ngay trên list `a`.",
                        code="a = [3, 1, 2]\na.sort()\nprint(a)", out=True),
                    mcq(OUT, ["`[1, 2, 3]`", "`None`", "`[3, 1, 2]`", "Lỗi"], 1,
                        "`sort()` sửa list tại chỗ và **trả về None**. Muốn có list mới, dùng `sorted(a)`.",
                        code="a = [3, 1, 2]\nb = a.sort()\nprint(b)", out=True),
                    fill('Điền tên phương thức để thêm "cam" vào cuối danh sách',
                         'fruits = ["táo", "lê"]\nfruits.____("cam")\nprint(fruits)', ["append"],
                         "`append(x)` thêm `x` vào cuối list.", expect="['táo', 'lê', 'cam']"),
                    mcq(OUT, ["`[1, 2]`", "`[1, 2, 3]`", "`[3]`", "Lỗi"], 1,
                        "`b = a` là alias: `a` và `b` cùng trỏ tới **một** list, nên sửa `b` cũng là sửa `a`.",
                        code="a = [1, 2]\nb = a\nb.append(3)\nprint(a)", out=True),
                ],
            },
            {
                "title": "Duyệt list & tuple",
                "questions": [
                    mcq(OUT, ["`9 21`", "`9 20`", "`4 21`", "`1 21`"], 0,
                        "max = 9, sum = 4 + 7 + 1 + 9 = 21.",
                        code="nums = [4, 7, 1, 9]\nprint(max(nums), sum(nums))", out=True),
                    mcq(OUT, ["`[0, 1, 4, 9]`", "`[1, 4, 9, 16]`", "`[0, 2, 4, 6]`", "`[0, 1, 4, 9, 16]`"], 0,
                        "x chạy qua 0, 1, 2, 3 nên x * x lần lượt là 0, 1, 4, 9.",
                        code="squares = [x * x for x in range(4)]\nprint(squares)", out=True),
                    mcq("Điểm khác biệt chính giữa **tuple** và **list** là gì?",
                        ["Tuple không thể thay đổi sau khi tạo", "Tuple chỉ chứa được số",
                         "List không có chỉ số", "Tuple không dùng được `len()`"], 0,
                        "Tuple là bất biến (immutable), còn list có thể sửa (mutable)."),
                    mcq("Điều gì xảy ra khi chạy đoạn code sau?",
                        ["`t` trở thành `(9, 2, 3)`", "Lỗi TypeError", "`t` trở thành `(9, 1, 2, 3)`", "Không có gì xảy ra"], 1,
                        "Tuple không hỗ trợ gán phần tử: `'tuple' object does not support item assignment`.",
                        code="t = (1, 2, 3)\nt[0] = 9"),
                    mcq(OUT, ["`0 An` rồi `1 Bình`", "`1 An` rồi `2 Bình`", "`An 0` rồi `Bình 1`", "Lỗi"], 0,
                        "`enumerate` trả về cặp (chỉ số, giá trị), chỉ số bắt đầu từ 0.",
                        code='for i, name in enumerate(["An", "Bình"]):\n    print(i, name)'),
                    arrange("Tạo list các số chẵn từ list `nums` bằng list comprehension",
                            ["[", "x", "for", "x", "in", "nums", "if", "x % 2 == 0", "]"],
                            ["while", "x % 2 == 1"],
                            "Cú pháp: `[biểu_thức for biến in iterable if điều_kiện]`."),
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 7
    {
        "slug": "dict-set",
        "title": "Dictionary & Set",
        "description": "Cặp khóa và giá trị, đếm tần suất, tập hợp",
        "color": "#2b70c9",
        "guide": """
```python
d = {"An": 8, "Bình": 6}
d["Chi"] = 9            # thêm hoặc sửa
d.get("Dũng", 0)        # 0 nếu không có khóa (không lỗi)
"An" in d               # True, vì `in` kiểm tra KHÓA
for k, v in d.items():  # duyệt cả khóa và giá trị
    print(k, v)
```

- Truy cập khóa không tồn tại bằng `d[k]` gây **KeyError**.
- Khóa phải là kiểu **bất biến** (str, int, tuple...). List **không** làm khóa được.
- **Đếm tần suất:** `count[x] = count.get(x, 0) + 1`.
- **Set** `{1, 2, 3}`: các phần tử không trùng nhau. `a & b` là giao, `a | b` là hợp, `a - b` là hiệu.
""",
        "lessons": [
            {
                "title": "Dictionary",
                "questions": [
                    mcq(OUT, ["`2`", "`1`", "`b`", "KeyError"], 0,
                        'Truy cập giá trị của khóa `"b"`.',
                        code='d = {"a": 1, "b": 2}\nprint(d["b"])', out=True),
                    mcq(OUT, ["`1`", "`2`", "`3`", "KeyError"], 1,
                        "Gán vào khóa mới sẽ thêm cặp khóa và giá trị, nên dict có 2 phần tử.",
                        code='d = {"a": 1}\nd["c"] = 3\nprint(len(d))', out=True),
                    mcq(OUT, ["`0`", "`None`", "KeyError", "`5`"], 0,
                        "`get(key, default)` trả về `default` khi không có khóa.",
                        code='d = {"x": 5}\nprint(d.get("y", 0))', out=True),
                    mcq('Với `d = {"a": 1}`, lệnh `print(d["z"])` sẽ...',
                        ["In ra `None`", "Gây KeyError", "In ra `0`", "In ra `z`"], 1,
                        "Dùng `d[k]` với khóa không tồn tại sẽ gây KeyError. Muốn an toàn hãy dùng `d.get(k)`."),
                    fill("Điền tên phương thức để duyệt cả khóa và giá trị",
                         'stock = {"bút": 3}\nfor k, v in stock.____():\n    print(k, v)', ["items"],
                         "`items()` trả về các cặp (khóa, giá trị).", expect="bút 3"),
                    mcq(OUT, ["`True False`", "`True True`", "`False True`", "`False False`"], 0,
                        "`in` trên dict chỉ kiểm tra **khóa**. 2 là giá trị, không phải khóa.",
                        code='d = {"a": 1, "b": 2, "c": 3}\nprint("b" in d, 2 in d)', out=True),
                ],
            },
            {
                "title": "Đếm tần suất & Set",
                "questions": [
                    mcq(OUT, ["`1`", "`2`", "`3`", "KeyError"], 1,
                        "Mẫu đếm tần suất: chữ 'a' xuất hiện 2 lần trong \"abca\".",
                        code='count = {}\nfor ch in "abca":\n    count[ch] = count.get(ch, 0) + 1\nprint(count["a"])', out=True),
                    mcq(OUT, ["`6`", "`3`", "`1`", "`2`"], 1,
                        "Set tự loại bỏ phần tử trùng: chỉ còn {1, 2, 3}.",
                        code="print(len({1, 2, 2, 3, 3, 3}))", out=True),
                    mcq(OUT, ["`{2, 3}`", "`{1, 2, 3, 4}`", "`{1, 4}`", "`{1}`"], 0,
                        "`&` là phép giao, lấy các phần tử có trong **cả hai** set.",
                        code="a = {1, 2, 3}\nb = {2, 3, 4}\nprint(a & b)", out=True),
                    mcq("Kiểu nào **không thể** làm khóa của dictionary?",
                        ["`str`", "`int`", "`tuple`", "`list`"], 3,
                        "Khóa phải hashable (bất biến). List có thể thay đổi nên không làm khóa được."),
                    mcq(OUT, ["`An Bình`", "`8 6`", "`An 8 Bình 6`", "Lỗi"], 0,
                        "Duyệt dict bằng `for` sẽ lấy các **khóa**.",
                        code='d = {"An": 8, "Bình": 6}\nfor name in d:\n    print(name, end=" ")', out=True),
                    arrange("Lấy danh sách các khóa của dict `d` dưới dạng list",
                            ["list", "(", "d", ".keys()", ")"], [".values()", "dict"],
                            "`d.keys()` trả về view các khóa; bọc trong `list()` để thành list."),
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 8
    {
        "slug": "ham",
        "title": "Hàm (Function)",
        "description": "def, return, tham số mặc định, phạm vi biến",
        "color": "#ffc800",
        "guide": """
```python
def area(w, h=1):       # h có giá trị mặc định
    return w * h

area(3)       # 3
area(3, 4)    # 12
area(h=2, w=5)  # truyền theo tên
```

- Hàm không có `return` (hoặc chỉ `print`) sẽ trả về **None**.
- `return` kết thúc hàm **ngay lập tức**.
- Có thể trả về nhiều giá trị: `return lo, hi` (thực chất là một tuple).
- Biến gán bên trong hàm là biến **cục bộ**, không ảnh hưởng biến toàn cục cùng tên.
- Truyền list vào hàm rồi sửa list (append...) thì list gốc **cũng bị đổi**.
""",
        "lessons": [
            {
                "title": "Định nghĩa hàm",
                "questions": [
                    mcq("Từ khóa nào dùng để định nghĩa hàm trong Python?",
                        ["`function`", "`def`", "`func`", "`define`"], 1,
                        "`def ten_ham(tham_so):`"),
                    mcq(OUT, ["`8`", "`4`", "`x * 2`", "`None`"], 0,
                        "double(4) trả về 4 * 2 = 8.",
                        code="def double(x):\n    return x * 2\nprint(double(4))", out=True),
                    mcq(OUT, ["`Hi An` rồi `None`", "`Hi An` rồi `Hi An`", "Chỉ `None`", "Lỗi"], 0,
                        "Hàm in \"Hi An\" nhưng không có `return`, nên `result` là None.",
                        code='def greet(name):\n    print("Hi", name)\nresult = greet("An")\nprint(result)'),
                    fill("Điền từ khóa để trả kết quả về cho nơi gọi hàm",
                         "def add(a, b):\n    ____ a + b\nprint(add(2, 3))", ["return"],
                         "`return` gửi giá trị về cho nơi gọi hàm.", expect="5"),
                    mcq(OUT, ["`15 6`", "`15 15`", "`5 6`", "Lỗi"], 0,
                        "f(5) dùng b = 10 nên ra 15; f(5, 1) ghi đè b = 1 nên ra 6.",
                        code="def f(a, b=10):\n    return a + b\nprint(f(5), f(5, 1))", out=True),
                    arrange("Sắp xếp để định nghĩa hàm tính bình phương rồi gọi thử",
                            ["def square(n):", "    return n * n", "print(square(3))"],
                            ["def square(n)", "    return n * 2"],
                            "Dòng `def` cần dấu `:`; thân hàm thụt lề; lời gọi hàm nằm ngoài thân hàm.", lines=True),
                ],
            },
            {
                "title": "Phạm vi biến & giá trị trả về",
                "questions": [
                    mcq(OUT, ["`10`", "`99`", "Lỗi", "`None`"], 0,
                        "`x = 99` trong hàm tạo ra biến **cục bộ**; biến `x` toàn cục vẫn là 10.",
                        code="x = 10\ndef change():\n    x = 99\nchange()\nprint(x)", out=True),
                    mcq(OUT, ["`2 9`", "`4 9`", "`(2, 9)`", "Lỗi"], 0,
                        "Hàm trả về tuple (2, 9), được tách (unpack) vào `lo` và `hi`.",
                        code="def stats(nums):\n    return min(nums), max(nums)\nlo, hi = stats([4, 9, 2])\nprint(lo, hi)", out=True),
                    mcq(OUT, ["`dương`", "`không dương`", "`None`", "Lỗi"], 1,
                        "0 > 0 sai nên chạy tới lệnh `return` thứ hai.",
                        code='def f(n):\n    if n > 0:\n        return "dương"\n    return "không dương"\nprint(f(0))', out=True),
                    mcq("Hàm không có lệnh `return` sẽ trả về gì?",
                        ["`0`", "`None`", "Chuỗi rỗng", "Gây lỗi"], 1,
                        "Mặc định hàm trả về `None`."),
                    mcq(OUT, ["`[]`", "`[1]`", "`[1, 1]`", "Lỗi"], 2,
                        "List được truyền theo tham chiếu: mỗi lần gọi đều append vào **cùng** list `a`.",
                        code="def f(lst):\n    lst.append(1)\na = []\nf(a)\nf(a)\nprint(a)", out=True),
                    fill("Điền tên tham số còn thiếu để gọi hàm bằng tham số theo tên",
                         'def info(name, age):\n    print(name, age)\ninfo(age=20, ____="An")', ["name"],
                         "Khi truyền theo tên (keyword argument) thì thứ tự không quan trọng.", expect="An 20"),
                ],
            },
        ],
    },
    # ------------------------------------------------------------------ 9
    {
        "slug": "loi-file",
        "title": "Xử lý lỗi, File & sys.argv",
        "description": "try/except, các loại lỗi thường gặp, đọc ghi file",
        "color": "#ff4b4b",
        "guide": """
```python
try:
    n = int(text)
except ValueError:
    print("Không phải số")
finally:
    print("Luôn chạy")
```

**Các lỗi thường gặp trong đề thi:**

- `ValueError`: đúng kiểu nhưng sai giá trị, ví dụ `int("abc")`.
- `TypeError`: sai kiểu, ví dụ `"5" + 3`, hoặc gán phần tử cho tuple/chuỗi.
- `IndexError`: chỉ số vượt phạm vi list/chuỗi.
- `KeyError`: khóa không có trong dict.
- `NameError`: dùng biến chưa được định nghĩa.
- `ZeroDivisionError`: chia cho 0.

**File:** `open(path, "r")` để đọc, `"w"` ghi đè, `"a"` ghi thêm. Dùng `with open(...) as f:` để file **tự đóng**.

**sys.argv:** `python3 app.py hello 5` → `sys.argv == ["app.py", "hello", "5"]`, mọi phần tử đều là **str**.
""",
        "lessons": [
            {
                "title": "try / except",
                "questions": [
                    mcq(OUT, ["`Chia cho 0!`", "`0`", "`inf`", "Chương trình dừng vì lỗi"], 0,
                        "ZeroDivisionError bị khối `except` bắt nên chương trình không dừng.",
                        code='try:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print("Chia cho 0!")', out=True),
                    mcq('`int("abc")` gây ra lỗi gì?',
                        ["TypeError", "ValueError", "NameError", "SyntaxError"], 1,
                        "Đối số đúng kiểu (`str`) nhưng giá trị không chuyển được thành số."),
                    mcq('`"5" + 3` gây ra lỗi gì?',
                        ["TypeError", "ValueError", "IndexError", "Không lỗi, kết quả là `8`"], 0,
                        "Không thể cộng `str` với `int` nên gây TypeError."),
                    mcq(OUT, ["`Ngoài phạm vi` rồi `Xong`", "Chỉ `Ngoài phạm vi`", "Chỉ `Xong`", "IndexError"], 0,
                        "IndexError bị `except` bắt; khối `finally` **luôn** chạy.",
                        code='a = [1, 2, 3]\ntry:\n    print(a[5])\nexcept IndexError:\n    print("Ngoài phạm vi")\nfinally:\n    print("Xong")'),
                    fill("Điền từ khóa để bắt lỗi khi chuyển đổi số",
                         'try:\n    n = int("x")\n____ ValueError:\n    print("Không phải số")', ["except"],
                         "Cấu trúc `try ... except LoaiLoi:`.", expect="Không phải số"),
                    mcq("Dùng một biến chưa được định nghĩa sẽ gây lỗi gì?",
                        ["NameError", "KeyError", "ValueError", "AttributeError"], 0,
                        "`NameError: name 'x' is not defined`."),
                ],
            },
            {
                "title": "File & sys.argv",
                "questions": [
                    mcq("Chế độ mở file nào sẽ **ghi đè** nội dung cũ?",
                        ['`"r"`', '`"w"`', '`"a"`', '`"rb"`'], 1,
                        '`"w"` xóa nội dung cũ rồi ghi mới; `"a"` ghi nối vào cuối file.'),
                    mcq("Chạy `python3 app.py hello 5` thì `sys.argv[1]` là gì?",
                        ['`"app.py"`', '`"hello"`', '`"5"`', "`5`"], 1,
                        "`sys.argv[0]` là tên file, các đối số bắt đầu từ chỉ số 1."),
                    mcq("Vẫn với lệnh trên, `sys.argv[2]` có kiểu dữ liệu gì?",
                        ["`int`", "`str`", "`float`", "`list`"], 1,
                        "Mọi phần tử của `sys.argv` đều là chuỗi. Cần `int(sys.argv[2])` để có số."),
                    arrange("Sắp xếp để in từng dòng của file data.txt (bỏ ký tự xuống dòng)",
                            ['with open("data.txt") as f:', "    for line in f:", "        print(line.strip())"],
                            ["    print(line.strip())", 'open("data.txt") as f:'],
                            "`with` tự đóng file; duyệt `f` sẽ lấy từng dòng.", lines=True),
                    fill("Điền tên phương thức để đọc toàn bộ nội dung file thành một chuỗi",
                         'with open("note.txt") as f:\n    text = f.____()', ["read"],
                         "`read()` đọc cả file; `readline()` đọc 1 dòng; `readlines()` trả về list các dòng."),
                    mcq("Lợi ích chính của `with open(...) as f:` là gì?",
                        ["File tự động được đóng khi ra khỏi khối lệnh", "Đọc file nhanh gấp đôi",
                         "Không cần chỉ định tên file", "Mở được cả file không tồn tại"], 0,
                        "Kể cả khi có lỗi xảy ra, file vẫn được đóng đúng cách."),
                ],
            },
        ],
    },
]
