# INFO1110 Foundation – Đáp án & hướng dẫn chấm (5 đề luyện tập)

> File dành cho **giảng viên**. Toàn bộ đáp án MCQ và lời giải Q21–Q22 đã được chạy thử bằng Python để xác nhận (mỗi câu MCQ chỉ có đúng 1 đáp án đúng).

## Bảng đáp án nhanh (Q1–Q20)

| Q | Đề 1 | Đề 2 | Đề 3 | Đề 4 | Đề 5 |
|---|---|---|---|---|---|
| 1 | D | B | A | C | B |
| 2 | B | D | C | A | C |
| 3 | C | A | D | B | C |
| 4 | A | C | B | D | A |
| 5 | D | B | A | C | D |
| 6 | C | D | B | A | D |
| 7 | B | A | C | D | B |
| 8 | A | C | D | B | A |
| 9 | A | B | C | D | A |
| 10 | C | D | A | B | C |
| 11 | B | A | D | C | B |
| 12 | D | B | C | A | D |
| 13 | A | C | B | D | C |
| 14 | B | A | D | C | B |
| 15 | C | D | B | A | D |
| 16 | C | B | A | D | C |
| 17 | D | A | C | B | A |
| 18 | B | C | D | A | B |
| 19 | A | D | B | C | A |
| 20 | C | B | A | D | C |

**Chấm Q21–Q22 (3 điểm/câu):** 1 điểm xử lý đầu vào đúng (`sys.argv` + ép kiểu / tham số hàm) · 1 điểm logic chính đúng · 1 điểm kết quả đúng định dạng (in ra / `return` đúng kiểu). Chấp nhận mọi cách giải khác cho ra cùng kết quả.

---

## Đề 1 – Cửa hàng, vé & hóa đơn

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **D** | Kiểu dữ liệu (type) | `3 > 2` là bool, `10 // 3` = 3 là int, `"7.5"` có ngoặc kép nên là str. |
| 2 | **B** | Toán tử số học (// % /) | `//` cho phần nguyên (4 giờ), `%` cho phần dư (35 phút). `/` cho ra float nên sai. |
| 3 | **C** | Công thức & độ ưu tiên toán tử | `**` được tính trước `*` và `/`, nên số mũ `hours / doubling_time` phải đặt trong ngoặc. |
| 4 | **A** | input() & ép kiểu | Giá có thể là số thập phân → `float`; số lượng nguyên → `int`. `int("2.50")` gây ValueError; nhân hai chuỗi gây TypeError; `int(...)` làm mất phần `.0`. |
| 5 | **D** | Chuỗi, escape & print | Trong chuỗi, `\t` là ký tự TAB và `\n` là xuống dòng. Muốn in dấu `\` phải viết `\\`. |
| 6 | **C** | Vòng for + biến đếm/cờ | Đếm = cộng 1 mỗi lần đúng điều kiện `> 50` (50 không tính). `else: count = 0` sẽ reset bộ đếm. |
| 7 | **B** | Vòng while | Cần cả hai điều kiện dừng: chưa đủ 20 **và** còn phần tử. Chỉ dùng `total < 20` sẽ gây IndexError khi danh sách hết. |
| 8 | **A** | range() | `stop` không được in ra: `range(100, 0, -5)` dừng sau 5. `range(100, 5, -5)` bỏ mất số 5. |
| 9 | **A** | if lồng nhau | B dùng `<= 18` nên người đúng 18 tuổi bị tính giá trẻ em; C đảo giá weekend/weekday; D đảo nhóm tuổi. |
| 10 | **C** | if / elif / else | `elif` chỉ chạy nhánh ĐẦU TIÊN đúng. 22 >= 15 đúng trước → "Warm"; nhánh `>= 20` không bao giờ tới được. |
| 11 | **B** | Gọi hàm với dữ liệu nhập | `input()` luôn trả về str → phải ép kiểu đúng với tham số: `float` cho distance, `int` cho passengers, đúng thứ tự. |
| 12 | **D** | Hàm & return | age=5 → 8 (không < 5); 17 → 8; 60 không < 60 nên rơi xuống `return 10`; 0 + 15 = 15. |
| 13 | **A** | Định nghĩa hàm | B sai thứ tự phép tính; C chỉ `print` nên hàm trả về None (lỗi khi format `:.2f`); D dùng 20 thay vì 0.2. |
| 14 | **B** | Phạm vi biến / truyền giá trị | Hàm chỉ nhận **bản sao giá trị**: `score`, `bonus` trong main không đổi (40, 9). `update(40, 9)` = 45; `update(9, 2)` = 11. |
| 15 | **C** | Chuỗi gọi hàm | Theo dõi thứ tự thực thi: welcome in 'Welcome aboard' → greet('MIA') → 'Enjoy your stay' → rồi mới tới greet('Mia') của main. |
| 16 | **C** | Đọc lỗi (dòng gây lỗi) | `"Result: " + 12` → TypeError ở dòng 4. Dòng 5 KHÔNG lỗi: `"2" * 3` = `"222"` (type hint `int` chỉ là gợi ý, Python không kiểm tra). |
| 17 | **D** | Lỗi logic | D kiểm tra `>= 50` trước nên mọi điểm từ 50 trở lên đều thành "Pass"; hai nhánh sau không bao giờ chạy. Quy tắc: xếp điều kiện từ HẸP/CAO nhất xuống rộng nhất. |
| 18 | **B** | Debug bằng print | 12 < 10 sai → bỏ qua; 7 < 10 đúng → dòng 6 in lần đầu "New minimum - 7". (Lỗi thật: `min_price` khởi tạo = 10 thay vì phần tử đầu tiên.) |
| 19 | **A** | Thiết kế test case | Bộ test tốt phủ cả trường hợp hợp lệ (biên = 5 ký tự), quá dài, quá ngắn và có khoảng trắng. Các bộ khác chỉ có 1 loại. |
| 20 | **C** | Input gây lỗi chương trình | `len(2026)` → TypeError (int không có độ dài). Danh sách rỗng thì vòng for không chạy, `total` = 0, không lỗi. |

**Q21 – lời giải mẫu**

```python
import sys

words = sys.argv[1:]
longest = words[0]
for word in words:
    if len(word) > len(longest):
        longest = word
print(longest)
```

**Q22 – lời giải mẫu**

```python
def group_by_first_letter(words: list) -> dict:
    groups = {}
    for word in words:
        letter = word[0]
        if letter not in groups:
            groups[letter] = []
        groups[letter].append(word)
    return groups
```

---

## Đề 2 – Trường học & thư viện

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **B** | Kiểu dữ liệu (type) | `"5" * 2` = `"55"` (str); `5 * 2.0` = 10.0 (float); `5 > 2` là bool. |
| 2 | **D** | Toán tử số học (// % /) | Chữ số hàng chục = `// 10`, chữ số hàng đơn vị = `% 10`. Đổi chỗ hai biểu thức (A) cho lại số ban đầu. |
| 3 | **A** | Công thức & độ ưu tiên toán tử | `**` có độ ưu tiên cao hơn `*`, nên `time ** 2` chỉ bình phương `time`. Các phương án khác bình phương sai thành phần. |
| 4 | **C** | input() & ép kiểu | `word * count` chỉ hợp lệ khi `count` là int (str * str → TypeError). `word + count` (str + int) cũng lỗi; D đo độ dài `word` thay vì chuỗi đã lặp. |
| 5 | **B** | Chuỗi, escape & print | B dùng nháy đơn bao ngoài nhưng chứa nháy đơn `Tom's` chưa escape → SyntaxError (nháy đơn kết thúc chuỗi sớm). |
| 6 | **D** | Vòng for + biến đếm/cờ | Mẫu "cờ": bắt đầu True, gặp 1 số vi phạm thì đặt False và KHÔNG BAO GIỜ đặt lại True. C bị phần tử cuối ghi đè. |
| 7 | **A** | Vòng while | B kiểm tra `>= 50` trước nên không ai được Distinction; C so sánh cả list với số (TypeError); D dùng `>` làm sai điểm biên 90 và 50. |
| 8 | **C** | range() | `stop` không được in, nên để in tới 30 phải đặt stop = 31. `range(3, 30, 3)` dừng ở 27. |
| 9 | **B** | if lồng nhau | A đảo 20%/10%; C đảo điều kiện thành viên; D gán nhầm giá trị cho nhánh trong (non-member > 100 bị 10%). |
| 10 | **D** | if / elif / else | Ba lệnh `if` ĐỘC LẬP (không phải elif) nên có thể in nhiều dòng. `else` chỉ gắn với `if level >= 1` – đã đúng nên không chạy. |
| 11 | **A** | Gọi hàm với dữ liệu nhập | `days` → int, `rate` → float, đúng thứ tự tham số. `int("0.25")` gây ValueError. |
| 12 | **B** | Hàm & return | 75 → 'D'; 64 → 'P' (không >= 65); 100 → 'HD'; `grade(49) + grade(85)` = 'F' + 'HD' = 'FHD' (nối chuỗi). |
| 13 | **C** | Định nghĩa hàm | A thiếu ngoặc quanh `(a + b)`; B không `return` (trả None); D thiếu tham số `h` → NameError. |
| 14 | **A** | Phạm vi biến / truyền giá trị | `tip` trong main vẫn 30 (hàm chỉ sửa bản sao). `total` được gán lại = 70. `adjust(10, 5)` = 15. |
| 15 | **D** | Chuỗi gọi hàm | `double(10)` đứng một mình: giá trị trả về bị bỏ đi, chỉ có dòng 'Doubling 10' được in. `print(double(1))` in 'Doubling 1' (bên trong hàm) rồi in 2. |
| 16 | **B** | Đọc lỗi (dòng gây lỗi) | Lần lặp i = 3 truy cập `names[3]` (chỉ có chỉ số 0–2) → IndexError **tại dòng 4**. Dòng 3 chỉ tạo range, không lỗi. |
| 17 | **A** | Lỗi logic | A dùng `<` thay vì `<=`: 1 giờ bị tính 5 (đúng ra là 0) và 3 giờ bị tính 12 (đúng ra là 5). Lỗi điểm biên. |
| 18 | **C** | Debug bằng print | 3 là số lẻ nên bị bỏ qua; số chẵn đầu tiên là 6, lúc đó `total` = 0 + 6 = 6. |
| 19 | **D** | Thiết kế test case | D chứa 1 ID hợp lệ + ID quá ngắn + sai chữ cái đầu + quá dài → kiểm được mọi nhánh. Các bộ khác chỉ chứa một loại. |
| 20 | **B** | Input gây lỗi chương trình | `int("abc")` → ValueError. `["1","2","3"]` chuyển được; danh sách rỗng cho kết quả 0. |

**Q21 – lời giải mẫu**

```python
import sys

numbers = []
for arg in sys.argv[1:]:
    numbers.append(int(arg))

largest = numbers[0]
smallest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
    if n < smallest:
        smallest = n

print("Largest:", largest)
print("Smallest:", smallest)
```

**Q22 – lời giải mẫu**

```python
def find_duplicates(numbers: list) -> list:
    seen = []
    duplicates = []
    for n in numbers:
        if n in seen and n not in duplicates:
            duplicates.append(n)
        seen.append(n)
    return duplicates
```

---

## Đề 3 – Game & streaming

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **A** | Kiểu dữ liệu (type) | `10 % 3` = 1 (int); `10 / 5` = 2.0 (phép `/` luôn ra float); `str(10)` = "10" (str). |
| 2 | **C** | Toán tử số học (// % /) | Cộng 2 trước khi chia nguyên: phần dư 3, 4 sẽ "nhảy" lên bội số tiếp theo, 0–2 giữ nguyên. A luôn làm tròn xuống. |
| 3 | **D** | Công thức & độ ưu tiên toán tử | Phải trừ hai bình phương TRƯỚC rồi mới nhân π nên cần ngoặc quanh `outer ** 2 - inner ** 2`. |
| 4 | **B** | input() & ép kiểu | Giữ nguyên là str để nối ("12"+"30"), và chỉ ép `int` khi cần cộng số. A, D cộng số cho cả hai; C làm ngược lại. |
| 5 | **A** | Chuỗi, escape & print | `print(a, b)` ngăn cách bằng DẤU CÁCH và in trên một dòng: `Score: 10 Lives: 3`. Muốn xuống dòng cần `\n` hoặc hai lệnh print. |
| 6 | **B** | Vòng for + biến đếm/cờ | Kiểm tra chia hết bằng `n % 3 == 0`, và CỘNG DỒN `total = total + n` (không gán `total = n`). |
| 7 | **C** | Vòng while | Phải kiểm tra `i < len(...)` TRƯỚC bằng `and` (short-circuit) để không truy cập `readings[i]` ngoài danh sách → tránh IndexError. |
| 8 | **D** | range() | Đếm lùi cần bước âm, và `stop` phải nằm sau số 2: 1 (hoặc 0) đều được. `range(20, 2, -2)` làm mất số 2. |
| 9 | **C** | if lồng nhau | A đảo kết quả của has_key ở nhánh level >= 10; B đảo hai nhánh cuối; D đảo nhánh level (nhóm level < 10 nhận kết quả của level >= 10). |
| 10 | **A** | if / elif / else | Nhánh 1: `False and True` = False. Nhánh 2: `False or True` = True → in "Continue". |
| 11 | **D** | Gọi hàm với dữ liệu nhập | Cả hai giá trị đều có thể có phần thập phân → ép `float`. `int("12.50")` gây ValueError; không ép kiểu thì str * str lỗi. |
| 12 | **C** | Hàm & return | `True and False` = False. Số 0 chia hết cho 2 (`0 % 2 == 0`) nên là số chẵn. |
| 13 | **B** | Định nghĩa hàm | 3 điểm cho mỗi trận THẮNG: `wins * 3 + draws` = 15 + 2 = 17. C không `return` nên kết quả là None. |
| 14 | **D** | Phạm vi biến / truyền giá trị | Lần gọi đầu bỏ qua giá trị trả về nên `xp` vẫn 100. Lần hai gán lại `xp = 125`. `bonus` trong main luôn 25. |
| 15 | **B** | Chuỗi gọi hàm | `label(100)` → thuế 1 lần = 110.0. `label(add_tax(100))` → `add_tax(100)` = 110 rồi `label` cộng thuế thêm lần nữa = 121.0. |
| 16 | **A** | Đọc lỗi (dòng gây lỗi) | Vòng lặp thứ hai tra `prices["cake"]` – khóa không tồn tại → KeyError tại dòng 5. |
| 17 | **C** | Lỗi logic | C dùng `< 12` và `< 19` nên tuổi 12 bị xếp là teen và tuổi 19 bị xếp là adult. Lỗi điểm biên. |
| 18 | **D** | Debug bằng print | `data[0]` = 4 không > 10; `data[1]` = 12 > 10 và position còn -1 → in "Found at index 1 with value 12". |
| 19 | **B** | Thiết kế test case | B phủ cả 4 nhóm: năm nhuận thường (2024), năm thường (2023), năm thế kỷ KHÔNG nhuận (1900), năm thế kỷ nhuận (2000). |
| 20 | **A** | Input gây lỗi chương trình | `values[0]` trên danh sách rỗng → IndexError. `"7".upper()` vẫn hợp lệ (chuỗi); phần tử thứ hai không được dùng. |

**Q21 – lời giải mẫu**

```python
import sys

numbers = []
for arg in sys.argv[1:]:
    numbers.append(int(arg))

increasing = True
for i in range(1, len(numbers)):
    if numbers[i] <= numbers[i - 1]:
        increasing = False
print(increasing)
```

**Q22 – lời giải mẫu**

```python
def classify_counts(scores: list) -> dict:
    counts = {'A': 0, 'B': 0, 'C': 0}
    for score in scores:
        if score >= 80:
            counts['A'] += 1
        elif score >= 60:
            counts['B'] += 1
        else:
            counts['C'] += 1
    return counts
```

---

## Đề 4 – Giao đồ ăn & thể dục

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **C** | Kiểu dữ liệu (type) | `True + 1` = 2 (bool tham gia phép cộng thành int); `10 / 2` = 5.0 (float); `[1, 2][0]` = 1 (int, phần tử đầu của list). |
| 2 | **A** | Toán tử số học (// % /) | Chia nguyên làm tròn LÊN: `(n + k - 1) // k`. D cho 48 → 5 (sai khi chia hết); B cho 53 → 4 (thiếu 1 hộp). |
| 3 | **B** | Công thức & độ ưu tiên toán tử | Căn bậc hai = `** 0.5` và phải áp dụng lên TỔNG, nên cần ngoặc: `(a ** 2 + b ** 2) ** 0.5`. |
| 4 | **D** | input() & ép kiểu | Nhập số thập phân → `float`. Kết quả cần số nguyên → bọc `int(...)` ở phép tính. A lỗi ValueError với "36.6"; B lỗi TypeError (str × int rồi / 5); C in ra số thập phân. |
| 5 | **C** | Chuỗi, escape & print | `1 - 2 - 3` là phép TRỪ số → in `-4`. `sep="-"` đổi dấu phân cách giữa các giá trị của print. |
| 6 | **A** | Vòng for + biến đếm/cờ | Điều kiện `result == -1` đảm bảo chỉ ghi nhận lần ĐẦU TIÊN. B ghi đè nên ra 35 (số cuối). |
| 7 | **D** | Vòng while | Lặp tới khi n về 0. `n >= 0` lặp vô hạn; `n % 10 > 0` dừng sớm khi gặp chữ số 0 (4031 → 4, sai). |
| 8 | **B** | range() | Số `stop` không được in → muốn có 100 phải đặt stop = 101. `range(10, 100)` có bước mặc định 1. |
| 9 | **D** | if lồng nhau | A đảo kết quả trong nhánh total >= 30; B đảo kết quả trong nhánh distance <= 5; C dùng `> 30` nên đơn đúng $30 bị coi là dưới 30. |
| 10 | **B** | if / elif / else | `day == "Sat"` đúng → vào khối ngoài; trong đó `hour < 8` sai, `hour < 12` đúng → "Brunch". Khối `elif` ngoài bị bỏ qua. |
| 11 | **C** | Gọi hàm với dữ liệu nhập | Chú ý THỨ TỰ tham số: (minutes, weight). B ép kiểu đúng nhưng truyền ngược vị trí; D lỗi vì `int("70.5")`. |
| 12 | **A** | Hàm & return | 1 → 5.0 (<= 1); 5.5 → 15.0 (không <= 5 nhưng <= 20); 0 → 5.0; `15.0 + 30.0` = 45.0. |
| 13 | **D** | Định nghĩa hàm | Tip = `bill * tip_percent / 100`; tổng = bill + tip. B chỉ trả về tip; C không `return` (None). |
| 14 | **C** | Phạm vi biến / truyền giá trị | Biến `price`, `percent` bên trong hàm là bản sao; main vẫn giữ 200.0 và 10.0. `apply_discount(180.0, 50)` = 180 - 90 = 90.0. |
| 15 | **A** | Chuỗi gọi hàm | `step_two(3)` in 'two 3', gọi `step_one(3)` in 'one 3' và trả 4 → nhân 2 = 8. Sau đó `step_one(8)` in 'one 8' và trả 9. |
| 16 | **D** | Đọc lỗi (dòng gây lỗi) | `label` là biến cục bộ của hàm; ra ngoài hàm nó không tồn tại → NameError ở dòng 4. |
| 17 | **B** | Lỗi logic | B dùng `< 15` nên người 15 tuổi rơi xuống nhóm kế tiếp và bị tính 10 thay vì 5. Lỗi điểm biên. |
| 18 | **A** | Debug bằng print | "sun" có 3 chữ cái (không > 3) nên bị bỏ qua; "moon" (4 chữ cái) là từ đầu tiên được đếm, lúc đó count = 1. |
| 19 | **C** | Thiết kế test case | C gồm: tam giác hợp lệ (3,4,5), trường hợp biên 1+2=3 (không hợp lệ), cạnh bằng 0, và một cạnh quá dài (10 > 2+3). Các bộ khác chỉ chứa toàn hợp lệ hoặc toàn không hợp lệ. |
| 20 | **D** | Input gây lỗi chương trình | `0 + "1"` → TypeError (không cộng được int với str). Float và int cộng với nhau bình thường; list rỗng cho 0. |

**Q21 – lời giải mẫu**

```python
import sys

count = 0
for word in sys.argv[1:]:
    if word == word[::-1]:
        count += 1
print(count)
```

**Q22 – lời giải mẫu**

```python
def total_per_customer(orders: list) -> dict:
    totals = {}
    for order in orders:
        name = order[0]
        amount = order[1]
        if name in totals:
            totals[name] += amount
        else:
            totals[name] = amount
    return totals
```

---

## Đề 5 – Du lịch, thời tiết & tài chính

| Q | Đáp án | Chủ đề | Giải thích |
|---|---|---|---|
| 1 | **B** | Kiểu dữ liệu (type) | `5 + 2.0` = 7.0 (float); `"5" + "2"` = "52" (str, nối chuỗi); `5 == 5.0` là True (bool). |
| 2 | **C** | Toán tử số học (// % /) | Số học đồng hồ = phép chia lấy DƯ: `(giờ + thêm) % 24`. D chỉ lấy dư của `hours_to_add` rồi cộng → 27. |
| 3 | **C** | Công thức & độ ưu tiên toán tử | Số mũ là cả tích `periods * years` nên phải đặt trong ngoặc; `principal` nhân SAU khi lũy thừa, không nằm trong cơ số. |
| 4 | **A** | input() & ép kiểu | Năm sinh phải ép `int` để trừ. B: `2030 - "1998"` lỗi; C: nối str với int bằng `+` lỗi; D in chữ "name" thay vì giá trị biến. |
| 5 | **D** | Chuỗi, escape & print | `str(5.00)` = "5.0" (Python bỏ số 0 thừa) nên in ra `Total: $5.0`. Muốn đúng 2 số lẻ phải dùng `:.2f`. |
| 6 | **D** | Vòng for + biến đếm/cờ | `ch in vowels` kiểm tra ký tự có nằm trong chuỗi nguyên âm; `count = count + 1` để cộng dồn (B luôn chỉ ra 1). |
| 7 | **B** | Vòng while | Vòng while chạy KHI điều kiện còn đúng → tiếp tục khi chưa đạt mục tiêu (`amount < 2000`). `!= 2000` lặp vô hạn vì số thực gần như không bao giờ bằng đúng 2000. |
| 8 | **A** | range() | Để in cả số 0 khi đếm lùi thì `stop` phải nhỏ hơn 0 (ví dụ -1). `range(50, 0, -10)` dừng ở 10. |
| 9 | **A** | if lồng nhau | B dùng `<= 15` nên 15 độ bị coi là lạnh; C đảo điều kiện mưa; D đảo kết quả ở nhánh mưa. |
| 10 | **C** | if / elif / else | `300 > 250` đúng ở nhánh `if` đầu tiên → in "Insufficient funds" và BỎ QUA các nhánh `elif`/`else` còn lại. |
| 11 | **B** | Gọi hàm với dữ liệu nhập | Tên thành phố đã là str nên truyền thẳng, đúng thứ tự (a, b). Ép `int` gây ValueError; `a + b` chỉ là 1 đối số; đảo thứ tự cho kết quả khác. |
| 12 | **D** | Hàm & return | Gọi hàm lồng nhau: `fee(5)` = 10, rồi `fee(10)` = (10-3)*5 = 35. Các lần khác: fee(2)=0, fee(3)=0, fee(10)=35. |
| 13 | **C** | Định nghĩa hàm | Phải cộng ba số trong ngoặc rồi mới chia 3 (A chỉ chia `c`); B không return; D thiếu tham số `c`. |
| 14 | **B** | Phạm vi biến / truyền giá trị | `add_one` không có `return` nên trả về None; `n = add_one(n)` gán n = None. Biến `n` trong hàm chỉ là bản sao. |
| 15 | **D** | Chuỗi gọi hàm | `swap_and_show('N','S')` gọi `show('S','N')` → "S-N", rồi `show('N','S')` → "N-S". Cuối cùng `show(y, x)` = `show('S','N')` → "S-N". |
| 16 | **C** | Đọc lỗi (dòng gây lỗi) | `int + float` hợp lệ (dòng 4) và `float / int` hợp lệ (dòng 5). Dòng 6 nối `str + float` bằng `+` → TypeError. |
| 17 | **A** | Lỗi logic | A kiểm tra điều kiện RỘNG (`> 10000`) trước, nên mọi thu nhập cao đều bị gán "low"; nhánh "high" không bao giờ chạy. |
| 18 | **B** | Debug bằng print | n = 10 là số chẵn → `n = 10 // 2` = 5; sau đó `steps` = 1 rồi mới in. Dòng print nằm SAU khi n đã được cập nhật. |
| 19 | **A** | Thiết kế test case | Kiểm thử giá trị BIÊN: hai biên hợp lệ (0, 100) và hai giá trị ngay ngoài biên (-1, 101). Các bộ khác không chạm tới điểm biên. |
| 20 | **C** | Input gây lỗi chương trình | `"2" > 5` so sánh str với int → TypeError. int và float so sánh được với nhau bình thường. |

**Q21 – lời giải mẫu**

```python
import sys

temps = []
for arg in sys.argv[1:]:
    temps.append(int(arg))

count = 0
for i in range(1, len(temps)):
    if temps[i] > temps[i - 1]:
        count += 1
print(count)
```

**Q22 – lời giải mẫu**

```python
def word_count(sentence: str) -> dict:
    counts = {}
    for word in sentence.split():
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts
```
