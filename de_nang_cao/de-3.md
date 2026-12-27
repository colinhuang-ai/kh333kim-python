# INFO1110 Advanced – Practice Exam 3

*Chủ đề ngữ cảnh: Thư viện & sách*

**Advanced Programming. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 60 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
title = "Data Structures"
print(title[:4], title[-1], title[5:-3], title[::-1][:3])
```

**A**  `Data s Structur ser`

**B**  `Data s Structu ses`

**C**  `Dat s Structu ser`

**D**  `Data s Structu ser`

---

### Question 2 (1 mark)

What will the following code print?

```python
raw = "  a,b ,,c "
parts = raw.strip().split(",")
print(parts, len(parts), "-".join(parts))
```

**A**  `['a', 'b', 'c'] 3 a-b-c`

**B**  `['a', 'b ', '', 'c'] 4 a-b --c`

**C**  `['a', 'b ', 'c'] 3 a-b -c`

**D**  `['a', 'b ', '', 'c'] 4 a-b -c`

---

### Question 3 (1 mark)

What will the following code print?

```python
def grow(lst):
    lst.append(len(lst))
    lst = lst + [99]
    return lst

base = [1]
out = grow(base)
print(base, out)
```

**A**  `[1] [1, 1, 99]`

**B**  `[1, 1, 99] [1, 1, 99]`

**C**  `[1, 1] [1, 99]`

**D**  `[1, 1] [1, 1, 99]`

---

### Question 4 (1 mark)

What will the following code print?

```python
library = {"Ann": ["dune", "emma"], "Ben": []}
library["Ben"].append("ulysses")
library.setdefault("Cy", []).append("dune")
for name in library:
    library[name].sort()
print(library["Ann"][0], len(library), library["Cy"])
```

**A**  `dune 2 ['dune']`

**B**  `dune 3 ['dune']`

**C**  `dune 3 []`

**D**  `emma 3 ['dune']`

---

### Question 5 (1 mark)

What will the following code print?

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(sorted(a & b), sorted(a - b), len(a | b))
```

**A**  `[3, 4] [1, 2] 5`

**B**  `[3, 4] [1, 2] 7`

**C**  `[1, 2, 3, 4, 5] [1, 2] 5`

**D**  `[3, 4] [5] 5`

---

### Question 6 (1 mark)

What will be the output of the following code?

```python
found = []
for n in range(2, 20):
    for d in range(2, n):
        if n % d == 0:
            break
    else:
        found.append(n)
print(found[-3:], len(found))
```

**A**  `[11, 13, 17] 7`

**B**  `[15, 17, 19] 8`

**C**  `[13, 17, 19] 8`

**D**  `[13, 17, 19] 18`

---

### Question 7 (1 mark)

What will be the output of the following code?

```python
nums = [4, 7, 1, 9, 3]
i = 0
best = nums[0]
while i < len(nums):
    if nums[i] < best:
        best = nums[i]
        i += 2
        continue
    i += 1
print(best, i)
```

**A**  `1 4`

**B**  `3 5`

**C**  `1 5`

**D**  `1 6`

---

### Question 8 (1 mark)

If the missing line is filled in correctly, the program should print the sum of the main diagonal (top-left to bottom-right) of a square matrix. For the matrix below the output should be `15`. Which of the following options is the correct missing code?

```python
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
total = 0
for i in range(len(m)):
    # ( code WILL go here )
print(total)
```

**A**  `total += m[i][i]`

**B**  `total += m[i][0]`

**C**  `total += m[i]`

**D**  `total += m[i][len(m) - i]`

---

### Question 9 (1 mark)

Complete the function so that it returns a new dictionary in which the keys and values are swapped. For example `swap({"a": 1, "b": 2})` should return `{1: 'a', 2: 'b'}`.

```python
def swap(d):
    result = {}
    for key in d:
        # ( code WILL go here )
    return result

print(swap({"a": 1, "b": 2}))
```

**A**  `result[key] = d[key]`

**B**  `result[d] = key`

**C**  `result[key] = key`

**D**  `result[d[key]] = key`

---

### Question 10 (1 mark)

The file `books.txt` contains one book per line in the form `title;author;year`:

```text
Dune;Herbert;1965
Emma;Austen;1815
Ulysses;Joyce;1922
```

If the missing lines are filled in correctly, the program should print the title of every book published after 1900 (`Dune` and `Ulysses`, one per line). Which of the following options is the correct missing code?

```python
with open("books.txt") as f:
    for line in f:
        # ( code WILL go here )
```

**A**
```python
title, author, year = line.split(";")
if year > 1900:
    print(title)
```

**B**
```python
title, author, year = line.split(",")
if int(year) > 1900:
    print(title)
```

**C**
```python
title, author, year = line.split(";")
if int(year) > 1900:
    print(title)
```

**D**
```python
title, author, year = line.split(";")
if int(year) < 1900:
    print(title)
```

---

### Question 11 (1 mark)

What will be printed after the following program is run?

```python
with open("notes.txt", "w") as f:
    f.write("one\ntwo\n")
with open("notes.txt", "a") as f:
    f.write("three")
with open("notes.txt") as f:
    lines = f.readlines()
print(len(lines), repr(lines[1]), repr(lines[-1]))
```

**A**  `3 'two\n' 'three'`

**B**  `3 'two' 'three'`

**C**  `4 'two\n' 'three'`

**D**  `3 'two\n' 'three\n'`

---

### Question 12 (1 mark)

What will be the output of the following code?

```python
def check(values):
    count = 0
    for v in values:
        try:
            if v < 0:
                raise ValueError("neg")
            count += v
        except ValueError:
            count -= 1
            continue
        finally:
            count += 100
    return count

print(check([5, -2, 3]))
```

**A**  `307`

**B**  `306`

**C**  `207`

**D**  `308`

---

### Question 13 (1 mark)

Which exception will be raised when the following code is run?

```python
nums = [1, 2, 3]
total = 0
for i in range(4):
    total += nums[i] / (i - 3)
```

**A**  `ZeroDivisionError`

**B**  `IndexError`

**C**  `TypeError`

**D**  `ValueError`

---

### Question 14 (1 mark)

What will be the output of the following code?

```python
def show(n):
    if n > 0:
        print(n)
        show(n - 1)
        print(n)

show(2)
```

**A**
```python
2
1
```

**B**
```python
1
2
```

**C**
```python
2
1
2
1
```

**D**
```python
2
1
1
2
```

---

### Question 15 (1 mark)

What will be the output of the following code?

```python
level = 1

def outer():
    level = 2

    def inner():
        return level + 1

    return inner()

print(outer(), level)
```

**A**  `2 1`

**B**  `3 1`

**C**  `3 2`

**D**  `2 2`

---

### Question 16 (1 mark)

What will be the output of the following code?

```python
a, b = 3, 8
a, b = b, a + b
a, b = b - a, a
print(a, b)
```

**A**  `3 8`

**B**  `8 11`

**C**  `11 8`

**D**  `3 11`

---

### Question 17 (1 mark)

What will be the output of the following code?

```python
class Book:
    count = 0

    def __init__(self, title):
        self.title = title
        Book.count += 1

    def rename(self, new):
        self.title = new

b1 = Book("A")
b2 = Book("B")
b3 = b1
b3.rename("C")
print(b1.title, b2.title, Book.count)
```

**A**  `A B 2`

**B**  `C B 3`

**C**  `C B 2`

**D**  `C C 2`

---

### Question 18 (1 mark)

You're writing a function `is_palindrome(text)` that returns True if the text reads the same forwards and backwards, ignoring spaces and upper/lower case (e.g. "Never odd or even" is True). Which of the following implementations would have a logic error, based on the above description?

**A**
```python
def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]
```

**B**
```python
def is_palindrome(text):
    cleaned = ""
    for ch in text:
        if ch != " ":
            cleaned += ch.lower()
    left = 0
    right = len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True
```

**C**
```python
def is_palindrome(text):
    cleaned = text.lower()
    return cleaned == cleaned[::-1]
```

**D**
```python
def is_palindrome(text):
    cleaned = "".join(text.lower().split())
    return cleaned == cleaned[::-1]
```

---

### Question 19 (1 mark)

The function below should return the average of the numbers in the list, and it must return 0 for an empty list. Currently `average([])` crashes. Which replacement for the marked line(s) fixes the problem without breaking other inputs?

```python
def average(nums):
    total = 0
    for n in nums:
        total += n
    # ( code WILL go here )

print(average([2, 4]), average([]), average([5]))
```

**A**  `return total / (len(nums) + 1)`

**B**  `return total // len(nums)`

**C**
```python
if len(nums) > 0:
    return total / len(nums)
```

**D**
```python
if len(nums) == 0:
    return 0
return total / len(nums)
```

---

### Question 20 (1 mark)

What will be the output of the following code?

```python
words = ["bb", "a", "ccc", "dd"]
longest = max(words, key=len)
shortest = min(words, key=len)
words.sort(reverse=True)
print(longest, shortest, words[0], words[-1])
```

**A**  `ccc a ccc a`

**B**  `ccc a dd a`

**C**  `ccc bb dd a`

**D**  `dd a ccc bb`

---

### Question 21 (3 marks)

Write a program that accepts a file name as a command line argument and prints the number of lines, the number of words and the number of characters in the file, separated by spaces. Do not count the newline character at the end of each line as a character. Blank lines still count as lines.

```text
Example: if text.txt contains
hello world
foo

bar baz qux

Input: python3 program.py text.txt
Output: 4 6 25
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Complete the following function so that it returns the word that appears most often in the list. If two or more words are tied, return the one that comes first alphabetically. If the list is empty, return None.

```text
Example:
Input: most_common(["b", "a", "b", "c", "a"])
Return: "a"
```

```python
def most_common(words: list):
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
