# INFO1110 Advanced – Đáp án & hướng dẫn chấm (5 đề nâng cao)

> File dành cho **giảng viên**. Toàn bộ đáp án MCQ và lời giải Q21–Q22 đã được chạy thử bằng Python để xác nhận (mỗi câu MCQ chỉ có đúng 1 đáp án đúng).

## Bảng đáp án nhanh (Q1–Q20)

| Q | Đề 1 | Đề 2 | Đề 3 | Đề 4 | Đề 5 |
|---|---|---|---|---|---|
| 1 | A | A | D | A | B |
| 2 | D | C | B | A | B |
| 3 | D | A | D | C | C |
| 4 | B | B | B | D | D |
| 5 | C | D | A | D | D |
| 6 | B | D | C | B | A |
| 7 | B | B | C | D | B |
| 8 | D | B | A | B | C |
| 9 | A | D | D | C | A |
| 10 | A | C | C | C | B |
| 11 | B | D | A | D | C |
| 12 | D | B | A | B | A |
| 13 | A | A | B | B | D |
| 14 | C | C | D | B | D |
| 15 | A | C | B | C | D |
| 16 | C | A | A | D | C |
| 17 | D | C | C | A | C |
| 18 | B | B | C | A | B |
| 19 | C | D | D | A | A |
| 20 | C | A | B | C | A |

**Chấm Q21–Q22 (3 điểm/câu):** 1 điểm xử lý đầu vào đúng (`sys.argv` + ép kiểu / tham số hàm) · 1 điểm logic chính đúng · 1 điểm kết quả đúng định dạng (in ra / `return` đúng kiểu). Chấp nhận mọi cách giải khác cho ra cùng kết quả.

---

## Đề 1 – Hồ sơ sinh viên

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **A** | Slicing & chỉ số âm | `[3:7]` lấy chỉ số 3–6 = "gram"; `[-4:]` là 4 ký tự cuối = "ming"; `[::3]` lấy chỉ số 0,3,6,9 = "pgmn". |
| 2 | **D** | Phương thức chuỗi | `strip()` bỏ khoảng trắng hai đầu, `replace` đổi mọi chữ l, rồi `split(",")` tách tại dấu phẩy (khoảng trắng sau dấu phẩy được giữ lại). |
| 3 | **D** | Phương thức list & alias/copy | `b = a` chỉ tạo thêm tên gọi cho CÙNG một list (alias), còn `a[:]` tạo bản sao mới. Nên a và b cùng đổi, c độc lập. |
| 4 | **B** | Dictionary | `get("kiwi", 0)` trả 0 khi chưa có khóa nên kiwi = 1. Điều kiện về pear đúng (2 < 5) nên pear bị xóa → còn 2 khóa. |
| 5 | **C** | Câu lệnh gây lỗi / tuple-set | Tuple là bất biến (immutable) nên không gán lại phần tử được → TypeError. List và set thì sửa được. |
| 6 | **B** | Vòng lặp lồng nhau | Các cặp (i, j) với j >= i: 1+2+3 + 4+6 + 9 = 25. Vòng trong bắt đầu từ `i`, không phải từ 1. |
| 7 | **B** | while / break / continue | Số lẻ cộng dồn: 1, 4, 9, 16. Tới n = 9 thì `total` = 16 > 10 → `break`. Khi thoát bằng `break`, nhánh `else` của while KHÔNG chạy. |
| 8 | **D** | List 2 chiều (hoàn thành code) | Mẫu "tìm lớn nhất": chỉ cập nhật khi tổng hàng hiện tại LỚN HƠN `best`. Gán thẳng sẽ lấy hàng cuối; `+=` ra tổng cả bảng. |
| 9 | **A** | Hàm + dict (hoàn thành code) | `counts[ch] += 1` gây KeyError ở lần gặp đầu tiên; `get(ch)` trả None nên `None + 1` lỗi; `= 1` làm mất số đếm. `get(ch, 0)` cho giá trị mặc định 0. |
| 10 | **A** | Đọc file (hoàn thành code) | Mỗi dòng: tách bằng dấu phẩy, lấy phần tử `[1]` (điểm), ép `int` (kể cả khi còn ký tự xuống dòng) rồi cộng dồn. Phần tử `[0]` là tên nên `int(...)` lỗi; không ép kiểu thì cộng str vào int lỗi. |
| 11 | **B** | Ghi/đọc file – kết quả | Chế độ "w" XÓA sạch nội dung cũ rồi ghi; "a" ghi nối vào cuối. Lần mở "w" thứ hai xóa A và B, sau đó chỉ còn C rồi D. |
| 12 | **D** | try / except / else / finally | `finally` luôn chạy NGAY TRƯỚC khi hàm thật sự trả về, nên "done" được in trước khi `print` bên ngoài in giá trị trả về. |
| 13 | **A** | Loại exception | `data["a"]` tồn tại (= 1) nên không có KeyError; `values[2]` vượt quá độ dài 2 của list → IndexError. |
| 14 | **C** | Đệ quy | f(7) = 7 + 5 + 3 + f(1) = 15 + 1 = 16. f(4) = 4 + 2 + f(0) = 6 + 1 = 7 (n <= 1 cũng trả 1). |
| 15 | **A** | Phạm vi biến & tham số mutable | Giá trị mặc định `bag=[]` chỉ được tạo MỘT LẦN khi định nghĩa hàm và dùng chung cho mọi lần gọi không truyền `bag`. Lần gọi thứ ba truyền list riêng nên độc lập. |
| 16 | **C** | Tham số mặc định / nhiều giá trị trả về | `return a, b, c` trả về một TUPLE; có thể gói lại (`result[2]`) hoặc tách ra ba biến. `/` luôn cho float (6.0). |
| 17 | **D** | Class cơ bản | `b = a` là cùng một đối tượng; `add` trả về `self` nên gọi nối tiếp được (5+3+2 = 10). `c` là đối tượng mới nên không làm đổi `a`. |
| 18 | **B** | Lỗi logic (triển khai sai) | Phương án sai chia cho `len(scores)` (tất cả điểm) thay vì số điểm đạt: [80, 40, 60] cho 46.67 thay vì 70.0. |
| 19 | **C** | Tìm cách sửa lỗi | Vừa duyệt vừa xóa phần tử của CHÍNH list đang lặp làm Python nhảy bỏ phần tử kế tiếp. Lặp trên bản sao `nums[:]` thì an toàn. |
| 20 | **C** | Sắp xếp / min / max / set | Chữ HOA đứng trước chữ thường khi sắp xếp ('Apple' < 'banana'). `sorted(key=len)` ra "fig" đầu tiên. `list.sort()` sắp xếp TẠI CHỖ và trả về None. |

**Q21 – lời giải mẫu**

```python
import sys

best_name = ""
best_score = -1
with open(sys.argv[1]) as f:
    for line in f:
        name, score = line.strip().split(",")
        if int(score) > best_score:
            best_score = int(score)
            best_name = name
print(best_name)
```

**Q22 – lời giải mẫu**

```python
def student_averages(students: list) -> dict:
    result = {}
    for student in students:
        marks = student["marks"]
        if len(marks) > 0:
            result[student["name"]] = round(sum(marks) / len(marks), 1)
    return result
```

---

## Đề 2 – Kho hàng & cửa hàng

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **A** | Slicing & chỉ số âm | `[1:4]` = chỉ số 1–3; `[-2:]` = 2 phần tử cuối; `[::-2]` đi ngược từ cuối, bước 2 → 60, 40, 20. |
| 2 | **C** | Phương thức chuỗi | `split("-", 2)` tách tối đa 2 lần nên phần cuối giữ nguyên "c-d". Chuỗi có 3 dấu `-`; "c" ở chỉ số 4; dấu `-` cuối cùng ở chỉ số 5. |
| 3 | **A** | Phương thức list & alias/copy | `append` thêm cả list thành MỘT phần tử; `extend` thêm từng phần tử; `insert(1, 0)` chèn vào chỉ số 1 và đẩy các phần tử sau sang phải. |
| 4 | **B** | Dictionary | Chỉ "milk" và "cake" có 4 chữ cái: 2 + 5 = 7. Khóa cuối cùng theo thứ tự thêm vào là "cake". |
| 5 | **D** | Câu lệnh gây lỗi / tuple-set | `list.index(x)` báo ValueError khi x không có trong list. `dict.get` trả None, còn slicing vượt biên thì không lỗi. |
| 6 | **D** | Vòng lặp lồng nhau | Các cặp a < b trong 1..4: chỉ (1, 3) và (2, 4) có tổng chẵn → 2. |
| 7 | **B** | while / break / continue | 100 → 50 → 25 → 12 → 6: sau 4 lần chia x mới < 10 nên thoát. |
| 8 | **B** | List 2 chiều (hoàn thành code) | Phải tính TỔNG của hàng rồi mới kiểm tra chẵn/lẻ. `row % 2` lỗi (list không chia dư được); `len(row)` đếm số phần tử, không phải tổng. |
| 9 | **D** | Hàm + dict (hoàn thành code) | Với giá trị là list, phải TẠO list rỗng cho khóa mới trước khi `append`. Gán `[w]` mỗi lần sẽ ghi đè; `append` ngay sẽ KeyError. |
| 10 | **C** | Đọc file (hoàn thành code) | Cần lọc các dòng bắt đầu bằng ERROR rồi lấy từ thứ hai (`split()[1]` bỏ luôn ký tự xuống dòng). `line[0]` chỉ là một ký tự; bỏ điều kiện lọc sẽ lấy cả dòng INFO. |
| 11 | **D** | Ghi/đọc file – kết quả | `f.write` không tự thêm ký tự xuống dòng nên file chỉ chứa "012" (3 ký tự). |
| 12 | **B** | try / except / else / finally | `int("7.5")` cũng là ValueError (không chuyển chuỗi thập phân thẳng sang int) nên bị bắt và thay bằng 0. |
| 13 | **A** | Loại exception | `3 * "2"` = `"222"` (lặp chuỗi, KHÔNG lỗi), sau đó `"222" + 1` cộng str với int → TypeError. |
| 14 | **C** | Đệ quy | Hàm đệ quy đưa ký tự đầu về CUỐI: mystery("abcd") = mystery("bcd") + "a" = ... = "dcba". Chuỗi 1 ký tự trả về chính nó. |
| 15 | **C** | Phạm vi biến & tham số mutable | `reset` gán `total` cục bộ (không có `global`) nên không ảnh hưởng. Trong `print`, đối số được tính từ trái sang phải: `total` = 8 rồi `add(1)` = 9. |
| 16 | **A** | Tham số mặc định / nhiều giá trị trả về | Tham số bỏ qua dùng giá trị mặc định; `discount=5` là tham số theo TÊN; `price(100, 0.2, 10)` = 120 - 10 = 110. |
| 17 | **C** | Class cơ bản | Mỗi đối tượng Cart có list `items` RIÊNG (tạo trong `__init__`). c1 có 2 món (3 + 12), c2 có 1 món (5). |
| 18 | **B** | Lỗi logic (triển khai sai) | `sorted(nums)[-2]` không loại bỏ giá trị trùng: [5, 5, 3] cho ra 5 (đúng ra 3), và [2, 2] cho ra 2 (đúng ra None). |
| 19 | **D** | Tìm cách sửa lỗi | Vòng trong phải bắt đầu từ `i + 1` để không dùng lại cùng một phần tử. Bắt đầu từ 1 vẫn sai khi i >= 1 vì j có thể bằng i (ví dụ [1, 3] với target 6). |
| 20 | **A** | Sắp xếp / min / max / set | `sort()` và `reverse()` đều sửa TẠI CHỖ; `a` nhận None. `sorted` tạo list mới. Sau `sort` data = [1,2,3], sau `reverse` = [3,2,1]. |

**Q21 – lời giải mẫu**

```python
import sys

totals = {}
with open(sys.argv[1]) as f:
    for line in f:
        name, qty = line.split()
        totals[name] = totals.get(name, 0) + int(qty)

for name in sorted(totals):
    print(f"{name}: {totals[name]}")
```

**Q22 – lời giải mẫu**

```python
def merge(a: dict, b: dict) -> dict:
    result = {}
    for key in a:
        result[key] = a[key]
    for key in b:
        result[key] = result.get(key, 0) + b[key]
    return result
```

---

## Đề 3 – Thư viện & sách

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **D** | Slicing & chỉ số âm | Chuỗi dài 15 ký tự. `[5:-3]` lấy từ chỉ số 5 đến TRƯỚC chỉ số -3 → "Structu". Đảo ngược rồi lấy 3 ký tự đầu → "ser". |
| 2 | **B** | Phương thức chuỗi | Hai dấu phẩy liền nhau tạo ra một chuỗi RỖNG trong kết quả `split`. `"b "` giữ nguyên khoảng trắng; `join` ghép lại bằng "-". |
| 3 | **D** | Phương thức list & alias/copy | `append` sửa chính list được truyền vào (base thành [1, 1]). `lst = lst + [99]` tạo list MỚI và gắn lại tên cục bộ nên base không đổi nữa. |
| 4 | **B** | Dictionary | `setdefault` tạo khóa "Cy" với list rỗng (nếu chưa có) rồi trả về list đó để `append`. Cuối cùng dictionary có 3 khóa. |
| 5 | **A** | Câu lệnh gây lỗi / tuple-set | `&` là giao, `-` là hiệu, `|` là hợp của hai tập hợp. Hợp có 5 phần tử khác nhau (phần tử trùng chỉ tính một lần). |
| 6 | **C** | Vòng lặp lồng nhau | Nhánh `else` của vòng `for` chỉ chạy khi vòng KHÔNG bị `break` – tức n không có ước nào → số nguyên tố. Có 8 số nguyên tố dưới 20. |
| 7 | **C** | while / break / continue | i=0,1 không nhỏ hơn 4 → i=2: 1 < 4 nên best=1, nhảy i += 2 → 4. Tại i=4: 3 không nhỏ hơn 1 → i=5 thì thoát. |
| 8 | **A** | List 2 chiều (hoàn thành code) | Phần tử trên đường chéo chính có chỉ số hàng = chỉ số cột: `m[i][i]`. `m[i]` là cả hàng (list) nên cộng vào số bị lỗi. |
| 9 | **D** | Hàm + dict (hoàn thành code) | Giá trị cũ `d[key]` trở thành khóa mới, khóa cũ trở thành giá trị. `result[d]` dùng cả dictionary làm khóa → TypeError (không hashable). |
| 10 | **C** | Đọc file (hoàn thành code) | Tách bằng đúng dấu `;`, ép năm sang `int` trước khi so sánh (so str với int gây TypeError), và dùng đúng chiều `>`. |
| 11 | **A** | Ghi/đọc file – kết quả | `readlines()` giữ nguyên ký tự `\n` ở cuối mỗi dòng. Dòng cuối "three" không có `\n` vì lúc ghi không thêm. |
| 12 | **A** | try / except / else / finally | `finally` chạy ở MỌI vòng, kể cả khi đã `continue`. Mỗi vòng +100; 5 → 105; -2 → -1 (104) rồi +100 = 204; +3 → 207; +100 = 307. |
| 13 | **B** | Loại exception | Ở i = 3, biểu thức `nums[i]` được tính TRƯỚC phép chia → `nums[3]` vượt biên gây IndexError trước khi kịp chia cho 0. |
| 14 | **D** | Đệ quy | Lệnh `print(n)` sau lời gọi đệ quy chạy khi các lời gọi "quay lại" (unwind): vào 2, vào 1, rồi in 1, in 2. |
| 15 | **B** | Phạm vi biến & tham số mutable | `inner` dùng biến `level` của hàm bao ngoài (= 2) nên trả về 3. `level` ở mức module vẫn là 1. |
| 16 | **A** | Tham số mặc định / nhiều giá trị trả về | Vế phải được tính xong hết rồi mới gán. (3, 8) → (8, 11) → (11 - 8, 8) = (3, 8). |
| 17 | **C** | Class cơ bản | `b3 = b1` không tạo đối tượng mới nên đổi tên qua b3 cũng đổi b1. `count` là thuộc tính của LỚP, chỉ tăng khi gọi `Book(...)` (2 lần). |
| 18 | **C** | Lỗi logic (triển khai sai) | Phương án sai chỉ đổi chữ thường mà quên bỏ khoảng trắng: "never odd or even" đảo ngược lại thành "neve ro ddo reven" nên cho False. |
| 19 | **D** | Tìm cách sửa lỗi | Cần kiểm tra list rỗng và trả về 0 TRƯỚC khi chia. Phương án cuối trả về None cho list rỗng; hai phương án còn lại làm sai kết quả cho list thường. |
| 20 | **B** | Sắp xếp / min / max / set | `key=len` so sánh theo độ dài. Sắp xếp giảm dần theo chữ cái: ['dd', 'ccc', 'bb', 'a'] nên phần tử đầu là "dd", cuối là "a". |

**Q21 – lời giải mẫu**

```python
import sys

lines = 0
words = 0
chars = 0
with open(sys.argv[1]) as f:
    for line in f:
        line = line.rstrip("\n")
        lines += 1
        words += len(line.split())
        chars += len(line)
print(lines, words, chars)
```

**Q22 – lời giải mẫu**

```python
def most_common(words: list):
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    best = None
    for w in counts:
        if best is None or counts[w] > counts[best] or (counts[w] == counts[best] and w < best):
            best = w
    return best
```

---

## Đề 4 – Thời tiết & nhật ký dữ liệu

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **A** | Slicing & chỉ số âm | `[:-5]` lấy mọi phần tử trừ 5 phần tử cuối → chỉ còn Mon, Tue. `[1::3]` lấy chỉ số 1 và 4 (Tue, Fri). `days[-3]` là phần tử thứ 3 từ cuối = Fri. |
| 2 | **A** | Phương thức chuỗi | "temperature" có 3 chữ e (chỉ số 1, 4, 10). `index` trả về vị trí đầu tiên (1). Bỏ hết chữ e còn "tmpratur" nên 3 ký tự đầu là "tmp". |
| 3 | **C** | Phương thức list & alias/copy | `remove(25)` chỉ xóa lần xuất hiện ĐẦU TIÊN → [21, 19, 25]. `pop()` lấy 25 ở cuối → [21, 19]; `insert(1, 25)` → [21, 25, 19]. |
| 4 | **D** | Dictionary | `e = d` là alias (cùng dictionary), `dict(d)` là bản sao độc lập. Nên thêm khóa "c" qua e thấy ở d, còn sửa f không ảnh hưởng d. |
| 5 | **D** | Câu lệnh gây lỗi / tuple-set | `int("3.0")` → ValueError vì chuỗi có dấu thập phân không chuyển thẳng sang int được. `float("3.0")` hợp lệ; `int(3.9)` cắt về 3. |
| 6 | **B** | Vòng lặp lồng nhau | `break` chỉ thoát vòng TRONG. Với mỗi i, vòng trong in các số j từ 0 tới i rồi thoát; sau đó thêm dấu `|`. |
| 7 | **D** | while / break / continue | Duyệt từ cuối: 1 → 9 → 11. Khi total = 11 (>= 10) thì dừng; lúc đó i đã giảm xuống 1. |
| 8 | **B** | List 2 chiều (hoàn thành code) | Vòng trong duyệt từng ô; đếm bằng `hot += 1`. Cộng `temp` sẽ ra tổng nhiệt độ; so sánh cả `row` (list) với số gây lỗi. |
| 9 | **C** | Hàm + dict (hoàn thành code) | Lần đầu `best_day` là None nên phải kiểm tra `best_day is None` trước (and short-circuit) để không tra `temps[None]` gây KeyError. |
| 10 | **C** | Đọc file (hoàn thành code) | Tách dòng bằng dấu phẩy, lấy phần tử `[1]` và ép `int`. Nếu không ép kiểu, list chứa chuỗi kèm `\n`; `list += int` gây TypeError. |
| 11 | **D** | Ghi/đọc file – kết quả | File có "con trỏ" đọc: `readline()` đọc dòng đầu rồi con trỏ tiến lên, nên `read()` sau đó chỉ trả về phần CÒN LẠI. |
| 12 | **B** | try / except / else / finally | Không có lỗi: try → else → finally (A B D E). Có lỗi: dừng try ngay tại phép chia, vào except rồi finally (A C E); `else` bị bỏ qua. |
| 13 | **B** | Loại exception | `int("x")` không chuyển được chuỗi không phải số → ValueError (khác với TypeError là sai KIỂU của giá trị). |
| 14 | **B** | Đệ quy | Hàm tính lũy thừa bằng đệ quy: 2^5 = 2·2^4 = 32 và 3^4 = (3^2)^2 = 81. |
| 15 | **C** | Phạm vi biến & tham số mutable | Dòng đầu sửa dictionary gốc (truyền tham chiếu). `d = {}` chỉ gắn lại tên cục bộ sang dictionary mới, nên `d[key] = 99` không ảnh hưởng `counts`. |
| 16 | **D** | Tham số mặc định / nhiều giá trị trả về | Đối số vị trí thứ hai điền vào `level`; `tag="net"` điền đích danh `tag`, còn `level` giữ mặc định "INFO". |
| 17 | **A** | Class cơ bản | `sum / len` luôn ra float (15.0, 7.0), còn đối tượng chưa có số liệu trả về `0` (int) theo nhánh `if`. |
| 18 | **A** | Lỗi logic (triển khai sai) | Khởi tạo `best = 0` sai khi dữ liệu toàn số âm: [-3, -1, -5] cho ra [0, 0, 0]. Nên khởi tạo bằng None hoặc phần tử đầu tiên. |
| 19 | **A** | Tìm cách sửa lỗi | Với cặp (i, i+1), chỉ số i lớn nhất hợp lệ là len - 2, tức `range(len(nums) - 1)`. `- 2` bỏ sót cặp cuối; bắt đầu từ 1 vẫn vượt biên. |
| 20 | **C** | Sắp xếp / min / max / set | Vòng lặp giữ nguyên THỨ TỰ xuất hiện đầu tiên (b, a, c). `set` loại trùng (3 phần tử); `sorted(..., reverse=True)` sắp giảm dần. |

**Q21 – lời giải mẫu**

```python
import sys

best_day = ""
best_temp = None
total = 0
count = 0
with open(sys.argv[1]) as f:
    for line in f:
        day, temp = line.strip().split(",")
        temp = int(temp)
        total += temp
        count += 1
        if best_temp is None or temp > best_temp:
            best_temp = temp
            best_day = day

print(f"Hottest: {best_day} ({best_temp})")
print(f"Average: {total / count:.1f}")
```

**Q22 – lời giải mẫu**

```python
def count_levels(lines: list) -> dict:
    counts = {}
    for line in lines:
        if line == "":
            continue
        level = line.split(":")[0]
        counts[level] = counts.get(level, 0) + 1
    return counts
```

---

## Đề 5 – Game & bảng xếp hạng

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **B** | Slicing & chỉ số âm | `[2:8:2]` = C, E, G. `[::-3]` đi ngược từ cuối: J, G, D, A. `[-4:-1]` = G, H, I. `[8:2]` rỗng vì bước dương mà start > stop. |
| 2 | **B** | Phương thức chuỗi | `capitalize()` chỉ viết hoa chữ đầu ("Fox"). Có 2 chữ o (brown, fox). `title()` viết hoa mỗi từ nên khác chuỗi gốc ("quick" → "Quick"). |
| 3 | **C** | Phương thức list & alias/copy | `[row, row]` chứa CÙNG một list hai lần nên đổi qua hàng đầu cũng đổi hàng thứ hai. `[[0, 0], [0, 0]]` tạo hai list riêng. |
| 4 | **D** | Dictionary | Đếm phiếu bằng `get(v, 0) + 1`. Vòng thứ hai chỉ cập nhật `winner` khi số phiếu LỚN HƠN, nên x (3 phiếu) thắng. |
| 5 | **D** | Câu lệnh gây lỗi / tuple-set | Khóa của dictionary phải hashable. List có thể thay đổi nên không làm khóa được (TypeError); tuple thì được. `1` và `1.0` coi là cùng khóa (không lỗi). |
| 6 | **A** | Vòng lặp lồng nhau | Đếm các cặp a <= b có tích <= 12 và tổng chia hết cho 3: (1,2), (1,5), (2,4), (3,3) = 4. `break` dừng vòng trong khi tích vượt 12. |
| 7 | **B** | while / break / continue | `pop(0)` lấy và xóa phần tử đầu. (5+3=8) → [8,1,8]; (8+1=9) → [8,9]; (8+9=17) → [17]. Tổng time = 8 + 9 + 17 = 34. |
| 8 | **C** | List 2 chiều (hoàn thành code) | Mỗi ô phải được thêm vào list HÀNG (`row`), rồi hàng được thêm vào bảng. `row[c] = ...` lỗi vì list rỗng chưa có chỉ số c. |
| 9 | **A** | Hàm + dict (hoàn thành code) | Khi tìm giá trị lớn nhất phải cập nhật CẢ tên lẫn điểm tốt nhất. Quên cập nhật `best_score` thì mọi điểm lớn hơn -1 đều ghi đè (kết quả sai là "Cy"). |
| 10 | **B** | Đọc file (hoàn thành code) | Cộng dồn theo khóa: giá trị mặc định 0 cho khóa mới (`get(name, 0)`) và ép `pts` sang `int`. `+=` trên khóa chưa tồn tại gây KeyError. |
| 11 | **C** | Ghi/đọc file – kết quả | Dòng trống `"\n"` sau `strip()` thành rỗng (False) nên không đếm → count = 2. Sau vòng lặp, `line` giữ dòng cuối "b=2\n" (4 ký tự). |
| 12 | **A** | try / except / else / finally | `raise` ở trong `validate` được bắt bởi `except` ở hàm gọi nó. Hai giá trị âm bị bỏ qua và in ra; hai giá trị hợp lệ được đếm → 2. |
| 13 | **D** | Loại exception | Khóa "Ann" có tồn tại. Lỗi nằm ở phép cộng `int + None` – hai kiểu không cộng được với nhau → TypeError. |
| 14 | **D** | Đệ quy | f(5) là số Fibonacci thứ 5 = 5. Đệ quy kép gọi tổng cộng 15 lần (cây gọi hàm có 15 nút). `print` tính `f(5)` trước rồi mới đọc `calls`. |
| 15 | **D** | Phạm vi biến & tham số mutable | `lst += [...]` với list sửa TẠI CHỖ (mở rộng chính list), còn `lst = lst + [...]` tạo list mới rồi gắn lại tên cục bộ nên bên ngoài không đổi. |
| 16 | **C** | Tham số mặc định / nhiều giá trị trả về | `return i, True` trả về tuple và được tách vào `idx`, `found`. In trực tiếp một tuple sẽ hiển thị dạng `(-1, False)`. |
| 17 | **C** | Class cơ bản | p: 3 → 2 (True) → -3 (False). q: 2 → 0 (False, vì 0 > 0 sai). Hàm `hit` trả về giá trị boolean, và lives vẫn giữ nguyên giá trị đã trừ. |
| 18 | **B** | Lỗi logic (triển khai sai) | `list.index` trả về lần xuất hiện ĐẦU TIÊN, không phải cuối cùng: last_index([1, 2, 1, 3], 1) cho 0 thay vì 2. |
| 19 | **A** | Tìm cách sửa lỗi | Mỗi vòng phải bỏ đi chữ số cuối: `n // 10`. `n / 10` cho float và gần như không bao giờ về 0; `n % 10` mắc kẹt ở chữ số cuối; `n -= 10` đếm sai. |
| 20 | **A** | Sắp xếp / min / max / set | So sánh chuỗi theo mã ký tự: chữ HOA < chữ thường. `sorted(...)[0]` = "Alice"; `max` = "carol"; `min(key=len)` lấy từ ngắn nhất xuất hiện sớm nhất ("bob"); "Dave" < "bob" là True. |

**Q21 – lời giải mẫu**

```python
import sys

numbers = []
with open(sys.argv[1]) as f:
    for line in f:
        line = line.strip()
        if line:
            numbers.append(int(line))

total = sum(numbers)
print(len(numbers), total, f"{total / len(numbers):.2f}")
```

**Q22 – lời giải mẫu**

```python
def rotate(items: list, k: int) -> list:
    if len(items) == 0:
        return []
    k = k % len(items)
    return items[len(items) - k:] + items[:len(items) - k]
```
