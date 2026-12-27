# INFO1110 Advanced – Practice Exam 1

*Chủ đề ngữ cảnh: Hồ sơ sinh viên*

**Advanced Programming. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 60 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
word = "programming"
print(word[3:7], word[-4:], word[::3])
```

**A**  `gram ming pgmn`

**B**  `gra ming pgmn`

**C**  `gram ming pgm`

**D**  `ogra ming pgmn`

---

### Question 2 (1 mark)

What will the following code print?

```python
text = "  Hello, World  "
result = text.strip().replace("l", "L").split(",")
print(result)
```

**A**  `['Hello', ' World']`

**B**  `['HeLLo', 'WorLd']`

**C**  `['HeLLo,', 'WorLd']`

**D**  `['HeLLo', ' WorLd']`

---

### Question 3 (1 mark)

What will the following code print?

```python
a = [1, 2, 3]
b = a
c = a[:]
b.append(4)
c.append(5)
print(a, b, c)
```

**A**  `[1, 2, 3] [1, 2, 3, 4] [1, 2, 3, 5]`

**B**  `[1, 2, 3, 4] [1, 2, 3, 4] [1, 2, 3, 4, 5]`

**C**  `[1, 2, 3, 4, 5] [1, 2, 3, 4, 5] [1, 2, 3, 5]`

**D**  `[1, 2, 3, 4] [1, 2, 3, 4] [1, 2, 3, 5]`

---

### Question 4 (1 mark)

What will the following code print?

```python
stock = {"apple": 5, "pear": 2}
stock["apple"] += 3
stock["kiwi"] = stock.get("kiwi", 0) + 1
if "pear" in stock and stock["pear"] < 5:
    del stock["pear"]
print(stock, len(stock))
```

**A**  `{'apple': 8, 'pear': 2, 'kiwi': 1} 3`

**B**  `{'apple': 8, 'kiwi': 1} 2`

**C**  `{'apple': 5, 'kiwi': 1} 2`

**D**  `{'apple': 8, 'kiwi': 1} 3`

---

### Question 5 (1 mark)

Consider the program below. Which of the following statements, placed at the marked position, would cause the program to exit with an error?

```python
point = (4, 7)
names = ["a", "b"]
tags = {1, 2}
# ( code WILL go here )
```

**A**  `names[0] = "z"`

**B**  `tags.add(3)`

**C**  `point[0] = 0`

**D**  `print(point[-1])`

---

### Question 6 (1 mark)

What will be the output of the following code?

```python
total = 0
for i in range(1, 4):
    for j in range(i, 4):
        total += i * j
print(total)
```

**A**  `36`

**B**  `25`

**C**  `14`

**D**  `19`

---

### Question 7 (1 mark)

What will be the output of the following code?

```python
n = 0
total = 0
while n < 10:
    n += 1
    if n % 2 == 0:
        continue
    if total > 10:
        break
    total += n
else:
    print("finished")
print(n, total)
```

**A**
```python
finished
10 25
```

**B**  `9 16`

**C**  `10 16`

**D**
```python
finished
9 16
```

---

### Question 8 (1 mark)

If the missing lines are filled in correctly, the program should print the largest row sum of the grid (for the grid below, `20`). Which of the following options is the correct missing code?

```python
grid = [[3, 8, 1], [9, 4, 7], [2, 6, 5]]
best = 0
for row in grid:
    # ( code WILL go here )
print(best)
```

**A**  `best = sum(row)`

**B**  `best += sum(row)`

**C**
```python
if row[0] > best:
    best = row[0]
```

**D**
```python
if sum(row) > best:
    best = sum(row)
```

---

### Question 9 (1 mark)

Complete the function so that it returns a dictionary with the number of times each character appears in the text. For example `letter_counts("hello")` should return `{'h': 1, 'e': 1, 'l': 2, 'o': 1}`.

```python
def letter_counts(text):
    counts = {}
    for ch in text:
        # ( code WILL go here )
    return counts

print(letter_counts("hello"))
```

**A**  `counts[ch] = counts.get(ch, 0) + 1`

**B**  `counts[ch] += 1`

**C**  `counts[ch] = 1`

**D**  `counts[ch] = counts.get(ch) + 1`

---

### Question 10 (1 mark)

The file `scores.txt` contains one student per line in the form `name,score`:

```text
Ann,90
Ben,75
Cy,82
```

If the missing lines are filled in correctly, the program should print the average score of all students. Which of the following options is the correct missing code?

```python
total = 0
count = 0
with open("scores.txt") as f:
    for line in f:
        # ( code WILL go here )
print(total / count)
```

**A**
```python
total += int(line.split(",")[1])
count += 1
```

**B**
```python
total += line.split(",")[1]
count += 1
```

**C**
```python
total += int(line.split(",")[0])
count += 1
```

**D**
```python
total += int(line)
count += 1
```

---

### Question 11 (1 mark)

What will be printed after the following program is run (assume `out.txt` does not exist before the program starts)?

```python
with open("out.txt", "w") as f:
    f.write("A\n")
with open("out.txt", "a") as f:
    f.write("B\n")
with open("out.txt", "w") as f:
    f.write("C")
with open("out.txt", "a") as f:
    f.write("D\n")
print(repr(open("out.txt").read()))
```

**A**  `'A\nB\nCD\n'`

**B**  `'CD\n'`

**C**  `'C\nD\n'`

**D**  `'A\nB\nC\nD\n'`

---

### Question 12 (1 mark)

What will be the output of the following code?

```python
def convert(s):
    try:
        n = int(s)
    except ValueError:
        print("bad")
        return -1
    else:
        print("ok")
        return n * 2
    finally:
        print("done")

print(convert("21"))
print(convert("x"))
```

**A**
```python
ok
42
done
bad
-1
done
```

**B**
```python
ok
done
42
bad
-1
done
```

**C**
```python
ok
42
done
bad
done
-1
```

**D**
```python
ok
done
42
bad
done
-1
```

---

### Question 13 (1 mark)

Which exception will be raised when the following code is run?

```python
data = {"a": 1}
values = [10, 20]
print(values[data["a"] + 1])
```

**A**  `IndexError`

**B**  `KeyError`

**C**  `TypeError`

**D**  `ValueError`

---

### Question 14 (1 mark)

What will be the output of the following code?

```python
def f(n):
    if n <= 1:
        return 1
    return n + f(n - 2)

print(f(7), f(4))
```

**A**  `15 6`

**B**  `28 10`

**C**  `16 7`

**D**  `16 6`

---

### Question 15 (1 mark)

What will be the output of the following code?

```python
def add_item(item, bag=[]):
    bag.append(item)
    return bag

x = add_item("a")
y = add_item("b")
z = add_item("c", ["z"])
print(x, y, z)
```

**A**  `['a', 'b'] ['a', 'b'] ['z', 'c']`

**B**  `['a'] ['b'] ['z', 'c']`

**C**  `['a'] ['a', 'b'] ['z', 'c']`

**D**  `['a', 'b'] ['a', 'b'] ['a', 'b', 'c']`

---

### Question 16 (1 mark)

What will be the output of the following code?

```python
def stats(nums):
    return min(nums), max(nums), sum(nums) / len(nums)

low, high, avg = stats([4, 8, 6])
print(low + high, avg)
result = stats([1, 2])
print(type(result).__name__, result[2])
```

**A**
```python
12 6
list 1.5
```

**B**
```python
48 6.0
tuple 1.5
```

**C**
```python
12 6.0
tuple 1.5
```

**D**
```python
12 6.0
tuple 2
```

---

### Question 17 (1 mark)

What will be the output of the following code?

```python
class Counter:
    def __init__(self, start):
        self.value = start

    def add(self, n):
        self.value += n
        return self

    def show(self):
        print("Value:", self.value)

a = Counter(5)
b = a
b.add(3).add(2)
a.show()
c = Counter(a.value)
c.add(1)
a.show()
```

**A**
```python
Value: 10
Value: 11
```

**B**
```python
Value: 5
Value: 5
```

**C**
```python
Value: 8
Value: 8
```

**D**
```python
Value: 10
Value: 10
```

---

### Question 18 (1 mark)

You're writing a function `avg_pass(scores)` that returns the average of only the scores that are 50 or more, or 0 if there are no such scores. Which of the following implementations would have a logic error, based on the above description?

**A**
```python
def avg_pass(scores):
    total = 0
    count = 0
    for s in scores:
        if s >= 50:
            total += s
            count += 1
    if count == 0:
        return 0
    return total / count
```

**B**
```python
def avg_pass(scores):
    total = 0
    for s in scores:
        if s >= 50:
            total += s
    if total == 0:
        return 0
    return total / len(scores)
```

**C**
```python
def avg_pass(scores):
    passing = []
    for s in scores:
        if s >= 50:
            passing.append(s)
    if len(passing) == 0:
        return 0
    return sum(passing) / len(passing)
```

**D**
```python
def avg_pass(scores):
    i = 0
    total = 0
    count = 0
    while i < len(scores):
        if scores[i] >= 50:
            total += scores[i]
            count += 1
        i += 1
    if count == 0:
        return 0
    return total / count
```

---

### Question 19 (1 mark)

The function below should remove every negative number from the list and return it. However, for the list `[-1, -2, 3, -4, 5]` it currently returns `[-2, 3, 5]` instead of `[3, 5]`. Which replacement for the marked line fixes the problem?

```python
def remove_negatives(nums):
    # ( code WILL go here )
        if n < 0:
            nums.remove(n)
    return nums

print(remove_negatives([-1, -2, 3, -4, 5]))
```

**A**  `for n in nums:`

**B**  `for n in range(len(nums)):`

**C**  `for n in nums[:]:`

**D**  `for n in nums.copy:`

---

### Question 20 (1 mark)

What will be the output of the following code?

```python
words = ["pear", "Apple", "fig", "banana"]
a = sorted(words)
b = sorted(words, key=len)
c = words.sort()
print(a[0], b[0], c, words[-1])
```

**A**  `apple fig None pear`

**B**  `Apple fig None banana`

**C**  `Apple fig None pear`

**D**  `Apple pear None pear`

---

### Question 21 (3 marks)

Write a program that accepts a file name as a command line argument. Each line of the file has the form `name,score`. Print the name of the student with the highest score (if two students tie, print the one that appears first in the file). Assume the file has at least one line.

```text
Example: if scores.txt contains
Ann,90
Ben,75
Cy,82

Input: python3 program.py scores.txt
Output: Ann
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Each student is a dictionary with a `"name"` and a list of `"marks"`. Complete the following function so that it returns a dictionary mapping each student's name to the average of their marks, rounded to 1 decimal place. Students with no marks must be left out of the result. The order of keys does not matter.

```text
Example:
Input: student_averages([{"name": "Ann", "marks": [80, 91]}, {"name": "Ben", "marks": []}])
Return: {'Ann': 85.5}
```

```python
def student_averages(students: list) -> dict:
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
