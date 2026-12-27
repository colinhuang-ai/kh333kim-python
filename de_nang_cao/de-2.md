# INFO1110 Advanced – Practice Exam 2

*Chủ đề ngữ cảnh: Kho hàng & cửa hàng*

**Advanced Programming. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 60 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
nums = [10, 20, 30, 40, 50, 60]
print(nums[1:4], nums[-2:], nums[::-2])
```

**A**  `[20, 30, 40] [50, 60] [60, 40, 20]`

**B**  `[20, 30, 40] [50, 60] [60, 40, 20, 10]`

**C**  `[20, 30] [50, 60] [60, 40, 20]`

**D**  `[20, 30, 40] [40, 50, 60] [60, 40, 20]`

---

### Question 2 (1 mark)

What will the following code print?

```python
s = "a-b-c-d"
print(s.split("-", 2), s.count("-"), s.find("c"), s.rfind("-"))
```

**A**  `['a', 'b', 'c', 'd'] 3 4 5`

**B**  `['a', 'b', 'c-d'] 3 2 5`

**C**  `['a', 'b', 'c-d'] 3 4 5`

**D**  `['a', 'b', 'c-d'] 4 4 3`

---

### Question 3 (1 mark)

What will the following code print?

```python
items = [5, 3, 8]
items.append([1, 2])
items.extend([9, 7])
items.insert(1, 0)
print(items, len(items))
```

**A**  `[5, 0, 3, 8, [1, 2], 9, 7] 7`

**B**  `[5, 0, 3, 8, 1, 2, 9, 7] 8`

**C**  `[5, 3, 8, [1, 2], 9, 7, 0] 7`

**D**  `[5, 0, 3, 8, [1, 2], [9, 7]] 6`

---

### Question 4 (1 mark)

What will the following code print?

```python
prices = {"tea": 3, "milk": 2, "cake": 5}
total = 0
for item, cost in prices.items():
    if len(item) == 4:
        total += cost
print(total, list(prices.keys())[-1])
```

**A**  `10 cake`

**B**  `7 cake`

**C**  `7 tea`

**D**  `5 cake`

---

### Question 5 (1 mark)

Consider the program below. Which of the following statements, placed at the marked position, would cause the program to exit with an error?

```python
text = "hello"
nums = [1, 2, 3]
info = {"k": 1}
# ( code WILL go here )
```

**A**  `text.upper()`

**B**  `info.get("z")`

**C**  `print(nums[1:10])`

**D**  `nums.index(9)`

---

### Question 6 (1 mark)

What will be the output of the following code?

```python
count = 0
for a in range(1, 5):
    for b in range(a + 1, 5):
        if (a + b) % 2 == 0:
            count += 1
print(count)
```

**A**  `3`

**B**  `4`

**C**  `6`

**D**  `2`

---

### Question 7 (1 mark)

What will be the output of the following code?

```python
x = 100
steps = 0
while True:
    x = x // 2
    steps += 1
    if x < 10:
        break
print(steps, x)
```

**A**  `3 12`

**B**  `4 6`

**C**  `4 12`

**D**  `5 3`

---

### Question 8 (1 mark)

If the missing lines are filled in correctly, the program should print the number of rows in the table whose sum is an even number (for the table below, `2`). Which of the following options is the correct missing code?

```python
table = [[1, 2], [3, 5], [4, 4], [7]]
even_rows = 0
for row in table:
    # ( code WILL go here )
print(even_rows)
```

**A**
```python
if row % 2 == 0:
    even_rows += 1
```

**B**
```python
if sum(row) % 2 == 0:
    even_rows += 1
```

**C**
```python
if len(row) % 2 == 0:
    even_rows += 1
```

**D**
```python
if sum(row) / 2 == 0:
    even_rows += 1
```

---

### Question 9 (1 mark)

Complete the function so that it groups words by their length. It should return a dictionary where each key is a length and each value is a list of the words with that length, in their original order. For example `group_by_length(["a", "bb", "c"])` should return `{1: ['a', 'c'], 2: ['bb']}`.

```python
def group_by_length(words):
    groups = {}
    for w in words:
        # ( code WILL go here )
    return groups

print(group_by_length(["a", "bb", "c"]))
```

**A**  `groups[len(w)] = [w]`

**B**  `groups[len(w)].append(w)`

**C**  `groups[w] = len(w)`

**D**
```python
if len(w) not in groups:
    groups[len(w)] = []
groups[len(w)].append(w)
```

---

### Question 10 (1 mark)

The file `log.txt` contains:

```text
INFO start
ERROR disk
INFO ok
ERROR net
```

If the missing line is filled in correctly, the program should print the list of error messages: `['disk', 'net']`. Which of the following options is the correct missing code?

```python
errors = []
with open("log.txt") as f:
    for line in f:
        # ( code WILL go here )
print(errors)
```

**A**
```python
if "ERROR" in line:
    errors.append(line)
```

**B**
```python
if line[0] == "ERROR":
    errors.append(line.split()[1])
```

**C**
```python
if line.startswith("ERROR"):
    errors.append(line.split()[1])
```

**D**  `errors.append(line.split()[1])`

---

### Question 11 (1 mark)

What will be printed after the following program is run?

```python
with open("nums.txt", "w") as f:
    for i in range(3):
        f.write(str(i))
with open("nums.txt") as f:
    data = f.read()
print(len(data), data)
```

**A**  `3 0 1 2`

**B**  `5 0 1 2`

**C**  `1 2`

**D**  `3 012`

---

### Question 12 (1 mark)

What will be the output of the following code?

```python
def parse(items):
    out = []
    for s in items:
        try:
            out.append(int(s))
        except ValueError:
            out.append(0)
    return out

print(parse(["4", "x", "7.5", "-2"]))
```

**A**  `[4, 0, 7, -2]`

**B**  `[4, 0, 0, -2]`

**C**  `[4, 0, 7.5, -2]`

**D**  `[0, 0, 0, 0]`

---

### Question 13 (1 mark)

Which exception will be raised when the following code is run?

```python
prices = {"tea": 3}
qty = "2"
print(prices["tea"] * qty + 1)
```

**A**  `TypeError`

**B**  `ValueError`

**C**  `KeyError`

**D**  `NameError`

---

### Question 14 (1 mark)

What will be the output of the following code?

```python
def mystery(s):
    if len(s) <= 1:
        return s
    return mystery(s[1:]) + s[0]

print(mystery("abcd"), mystery("x"))
```

**A**  `abcd x`

**B**  `dcb x`

**C**  `dcba x`

**D**  `bcda x`

---

### Question 15 (1 mark)

What will be the output of the following code?

```python
total = 0

def add(n):
    global total
    total += n
    return total

def reset():
    total = 0

add(5)
add(3)
reset()
print(total, add(1))
```

**A**  `0 1`

**B**  `9 9`

**C**  `8 9`

**D**  `8 1`

---

### Question 16 (1 mark)

What will be the output of the following code?

```python
def price(base, tax=0.1, discount=0):
    return round(base * (1 + tax) - discount, 2)

print(price(100), price(100, discount=5), price(100, 0.2, 10))
```

**A**  `110.0 105.0 110.0`

**B**  `110.0 100.0 110.0`

**C**  `110.0 105.0 120.0`

**D**  `100.0 95.0 110.0`

---

### Question 17 (1 mark)

What will be the output of the following code?

```python
class Cart:
    def __init__(self):
        self.items = []

    def add(self, name, price):
        self.items.append((name, price))

    def total(self):
        t = 0
        for item in self.items:
            t += item[1]
        return t

c1 = Cart()
c2 = Cart()
c1.add("pen", 3)
c1.add("book", 12)
c2.add("cup", 5)
print(c1.total(), c2.total(), len(c1.items))
```

**A**  `20 20 3`

**B**  `15 17 2`

**C**  `15 5 2`

**D**  `15 5 4`

---

### Question 18 (1 mark)

You're writing a function `second_largest(nums)` that returns the second largest DISTINCT value in the list, or None if there are fewer than 2 distinct values. For example `[5, 5, 3]` returns 3 and `[2, 2]` returns None. Which of the following implementations would have a logic error, based on the above description?

**A**
```python
def second_largest(nums):
    unique = sorted(set(nums))
    if len(unique) < 2:
        return None
    return unique[-2]
```

**B**
```python
def second_largest(nums):
    if len(nums) < 2:
        return None
    return sorted(nums)[-2]
```

**C**
```python
def second_largest(nums):
    first = None
    second = None
    for n in nums:
        if first is None or n > first:
            second = first
            first = n
        elif n != first and (second is None or n > second):
            second = n
    return second
```

**D**
```python
def second_largest(nums):
    if not nums:
        return None
    big = max(nums)
    rest = []
    for n in nums:
        if n != big:
            rest.append(n)
    if len(rest) == 0:
        return None
    return max(rest)
```

---

### Question 19 (1 mark)

The function below should return the index pair `(i, j)` of two DIFFERENT elements that add up to the target (each element may be used only once). However, `find_pair([3, 5, 2, 4], 6)` currently returns `(0, 0)` instead of `(2, 3)`. Which replacement for the marked line makes the function correct for all inputs?

```python
def find_pair(nums, target):
    for i in range(len(nums)):
        # ( code WILL go here )
            if nums[i] + nums[j] == target:
                return (i, j)
    return None

print(find_pair([3, 5, 2, 4], 6))
```

**A**  `for j in range(i, len(nums)):`

**B**  `for j in range(len(nums) - 1):`

**C**  `for j in range(1, len(nums)):`

**D**  `for j in range(i + 1, len(nums)):`

---

### Question 20 (1 mark)

What will be the output of the following code?

```python
data = [3, 1, 2]
a = data.sort()
b = sorted(data, reverse=True)
data.reverse()
print(a, b, data)
```

**A**  `None [3, 2, 1] [3, 2, 1]`

**B**  `[1, 2, 3] [3, 2, 1] [3, 2, 1]`

**C**  `None [3, 2, 1] [1, 2, 3]`

**D**  `None [1, 2, 3] [3, 2, 1]`

---

### Question 21 (3 marks)

Write a program that accepts a file name as a command line argument. Each line of the file has the form `item quantity` (separated by a space), and the same item may appear on several lines. Print the total quantity of each item in alphabetical order of item name, one per line, in the form `name: total`.

```text
Example: if stock.txt contains
apple 3
pear 2
apple 4

Input: python3 program.py stock.txt
Output:
apple: 7
pear: 2
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Complete the following function so that it returns a NEW dictionary with the quantities of two inventories added together. Items that appear in only one inventory keep their quantity. The original dictionaries must not be changed.

```text
Example:
Input: merge({'x': 1, 'y': 2}, {'y': 3, 'z': 4})
Return: {'x': 1, 'y': 5, 'z': 4}
```

```python
def merge(a: dict, b: dict) -> dict:
```

*Write your answer below:*

```python







```

---

## Answer sheet (Q1–Q20)

| Q | Answer | Q | Answer |
|---|---|---|---|
| 1 |  | 11 |  |
| 2 |  | 12 |  |
| 3 |  | 13 |  |
| 4 |  | 14 |  |
| 5 |  | 15 |  |
| 6 |  | 16 |  |
| 7 |  | 17 |  |
| 8 |  | 18 |  |
| 9 |  | 19 |  |
| 10 |  | 20 |  |
