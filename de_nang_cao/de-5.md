# INFO1110 Advanced – Practice Exam 5

*Chủ đề ngữ cảnh: Game & bảng xếp hạng*

**Advanced Programming. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 60 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
code = "ABCDEFGHIJ"
print(code[2:8:2], code[::-3], code[-4:-1], len(code[8:2]))
```

**A**  `CEG JGDA GHIJ 0`

**B**  `CEG JGDA GHI 0`

**C**  `CEG JGD GHI 0`

**D**  `CDEFGH JGDA GHI 6`

---

### Question 2 (1 mark)

What will the following code print?

```python
s = "The quick brown fox"
words = s.split()
print(len(words), words[-1].capitalize(), s.lower().count("o"), s.title() == s)
```

**A**  `4 FOX 2 False`

**B**  `4 Fox 2 False`

**C**  `4 Fox 2 True`

**D**  `3 Fox 2 False`

---

### Question 3 (1 mark)

What will the following code print?

```python
row = [0, 0]
grid = [row, row]
grid[0][0] = 5
other = [[0, 0], [0, 0]]
other[0][0] = 5
print(grid, other)
```

**A**  `[[5, 0], [0, 0]] [[5, 0], [0, 0]]`

**B**  `[[5, 0], [5, 0]] [[5, 0], [5, 0]]`

**C**  `[[5, 0], [5, 0]] [[5, 0], [0, 0]]`

**D**  `[[5, 0], [0, 0]] [[5, 0], [5, 0]]`

---

### Question 4 (1 mark)

What will the following code print?

```python
votes = ["x", "y", "x", "z", "x", "y"]
tally = {}
for v in votes:
    tally[v] = tally.get(v, 0) + 1
winner = None
for name in tally:
    if winner is None or tally[name] > tally[winner]:
        winner = name
print(tally, winner)
```

**A**  `{'x': 3, 'y': 2, 'z': 1} z`

**B**  `{'x': 3, 'y': 2, 'z': 1} y`

**C**  `{'x': 1, 'y': 1, 'z': 1} x`

**D**  `{'x': 3, 'y': 2, 'z': 1} x`

---

### Question 5 (1 mark)

Consider the program below. Which of the following statements, placed at the marked position, would cause the program to exit with an error?

**A**  `d = {(1, 2): "a"}`

**B**  `d = {"a": [1, 2]}`

**C**  `d = {1: "a", 1.0: "b"}`

**D**  `d = {[1, 2]: "a"}`

---

### Question 6 (1 mark)

What will be the output of the following code?

```python
pairs = 0
for a in range(1, 6):
    for b in range(a, 6):
        if a * b > 12:
            break
        if (a + b) % 3 == 0:
            pairs += 1
print(pairs)
```

**A**  `4`

**B**  `5`

**C**  `3`

**D**  `6`

---

### Question 7 (1 mark)

What will be the output of the following code?

```python
queue = [5, 3, 8, 1]
time = 0
while len(queue) > 1:
    first = queue.pop(0)
    second = queue.pop(0)
    time += first + second
    queue.append(first + second)
print(time, queue)
```

**A**  `17 [17]`

**B**  `34 [17]`

**C**  `34 [8, 9]`

**D**  `26 [17]`

---

### Question 8 (1 mark)

If the missing line is filled in correctly, the program should build a multiplication table where row `r` contains `r * c` for each column `c`. With 3 rows and 4 columns, `table[2]` should be `[0, 2, 4, 6]`. Which of the following options is the correct missing code?

```python
rows = 3
cols = 4
table = []
for r in range(rows):
    row = []
    for c in range(cols):
        # ( code WILL go here )
    table.append(row)
print(table[2])
```

**A**  `row.append(r + c)`

**B**  `table.append(r * c)`

**C**  `row.append(r * c)`

**D**  `row[c] = r * c`

---

### Question 9 (1 mark)

The dictionary maps each player to a score (e.g. `{"Ann": 5, "Ben": 9, "Cy": 7}`). Complete the function so that it returns the name of the player with the highest score (`"Ben"` for the example).

```python
def top_player(scores):
    best_name = None
    best_score = -1
    for name, score in scores.items():
        # ( code WILL go here )
    return best_name

print(top_player({"Ann": 5, "Ben": 9, "Cy": 7}))
```

**A**
```python
if score > best_score:
    best_name = name
    best_score = score
```

**B**
```python
if score > best_score:
    best_name = name
```

**C**
```python
if score > best_score:
    best_score = score
```

**D**
```python
if name > best_name:
    best_name = name
```

---

### Question 10 (1 mark)

The file `scores.txt` contains one result per line in the form `name points`:

```text
Ann 5
Ben 9
Ann 4
Ben 1
```

If the missing line is filled in correctly, the program should print each player's total points: `{'Ann': 9, 'Ben': 10}`. Which of the following options is the correct missing code?

```python
totals = {}
with open("scores.txt") as f:
    for line in f:
        name, pts = line.split()
        # ( code WILL go here )
print(totals)
```

**A**  `totals[name] += int(pts)`

**B**  `totals[name] = totals.get(name, 0) + int(pts)`

**C**  `totals[name] = int(pts)`

**D**  `totals[name] = totals.get(name, 0) + pts`

---

### Question 11 (1 mark)

What will be printed after the following program is run?

```python
with open("cfg.txt", "w") as f:
    f.write("a=1\n\nb=2\n")
count = 0
with open("cfg.txt") as f:
    for line in f:
        if line.strip():
            count += 1
print(count, len(line))
```

**A**  `3 4`

**B**  `2 3`

**C**  `2 4`

**D**  `2 0`

---

### Question 12 (1 mark)

What will be the output of the following code?

```python
def validate(age):
    if age < 0:
        raise ValueError("negative")
    return age

def run(values):
    ok = 0
    for v in values:
        try:
            validate(v)
            ok += 1
        except ValueError:
            print("skip", v)
    return ok

print(run([5, -1, 7, -3]))
```

**A**
```python
skip -1
skip -3
2
```

**B**
```python
skip -1
skip -3
4
```

**C**
```python
skip -1
2
```

**D**  `2`

---

### Question 13 (1 mark)

Which exception will be raised when the following code is run?

```python
scores = {"Ann": 5}
bonus = None
total = scores["Ann"] + bonus
```

**A**  `KeyError`

**B**  `ValueError`

**C**  `AttributeError`

**D**  `TypeError`

---

### Question 14 (1 mark)

What will be the output of the following code?

```python
calls = 0

def f(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return f(n - 1) + f(n - 2)

print(f(5), calls)
```

**A**  `5 5`

**B**  `8 15`

**C**  `5 9`

**D**  `5 15`

---

### Question 15 (1 mark)

What will be the output of the following code?

```python
def add_a(lst):
    lst += [1]

def add_b(lst):
    lst = lst + [2]

nums = [0]
add_a(nums)
add_b(nums)
print(nums)
```

**A**  `[0]`

**B**  `[0, 1, 2]`

**C**  `[0, 2]`

**D**  `[0, 1]`

---

### Question 16 (1 mark)

What will be the output of the following code?

```python
def find(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i, True
    return -1, False

idx, found = find(["x", "y", "z"], "y")
print(idx, found, find([], "q"))
```

**A**  `1 True -1 False`

**B**  `(1, True) (-1, False)`

**C**  `1 True (-1, False)`

**D**  `1 True [-1, False]`

---

### Question 17 (1 mark)

What will be the output of the following code?

```python
class Player:
    def __init__(self, name, lives=3):
        self.name = name
        self.lives = lives

    def hit(self, damage=1):
        self.lives -= damage
        return self.lives > 0

p = Player("Ann")
q = Player("Ben", 2)
alive = [p.hit(), q.hit(2), p.hit(5)]
print(alive, p.lives, q.lives)
```

**A**  `[True, False, False] 3 2`

**B**  `[True, True, False] -3 0`

**C**  `[True, False, False] -3 0`

**D**  `[True, False, False] -3 2`

---

### Question 18 (1 mark)

You're writing a function `last_index(items, target)` that returns the index of the LAST occurrence of target in the list, or -1 if it does not appear. For example `last_index([1, 2, 1, 3], 1)` returns 2. Which of the following implementations would have a logic error, based on the above description?

**A**
```python
def last_index(items, target):
    result = -1
    for i in range(len(items)):
        if items[i] == target:
            result = i
    return result
```

**B**
```python
def last_index(items, target):
    if target not in items:
        return -1
    return items.index(target)
```

**C**
```python
def last_index(items, target):
    i = len(items) - 1
    while i >= 0:
        if items[i] == target:
            return i
        i -= 1
    return -1
```

**D**
```python
def last_index(items, target):
    for i in range(len(items) - 1, -1, -1):
        if items[i] == target:
            return i
    return -1
```

---

### Question 19 (1 mark)

The function below should return how many digits a positive whole number has (`digits(123)` is 3, `digits(1000)` is 4). However, it never finishes or gives wrong results. Which replacement for the marked line fixes the problem?

```python
def digits(n):
    count = 0
    while n > 0:
        count += 1
        # ( code WILL go here )
    return count

print(digits(123), digits(5), digits(1000))
```

**A**  `n = n // 10`

**B**  `n = n / 10`

**C**  `n -= 10`

**D**  `n = n % 10`

---

### Question 20 (1 mark)

What will be the output of the following code?

```python
names = ["bob", "Alice", "carol", "Dave"]
print(sorted(names)[0], max(names), min(names, key=len), names[-1] < names[0])
```

**A**  `Alice carol bob True`

**B**  `alice carol bob True`

**C**  `Alice Dave bob False`

**D**  `Alice carol Dave True`

---

### Question 21 (3 marks)

Write a program that accepts a file name as a command line argument. The file contains one whole number per line, and may contain blank lines which must be ignored. Print the count of numbers, their total, and their average rounded to 2 decimal places, separated by spaces. Assume the file contains at least one number.

```text
Example: if nums.txt contains
10

20
35

Input: python3 program.py nums.txt
Output: 3 65 21.67
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Complete the following function so that it returns a new list with the items rotated to the right by `k` places (the last `k` items move to the front). `k` may be larger than the length of the list. If the list is empty, return an empty list.

```text
Example:
Input: rotate([1, 2, 3, 4, 5], 2)
Return: [4, 5, 1, 2, 3]
```

```python
def rotate(items: list, k: int) -> list:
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
