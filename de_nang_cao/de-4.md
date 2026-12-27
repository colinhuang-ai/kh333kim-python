# INFO1110 Advanced – Practice Exam 4

*Chủ đề ngữ cảnh: Thời tiết & nhật ký dữ liệu*

**Advanced Programming. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 60 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print(days[2:5], days[-3], days[:-5], days[1::3])
```

**A**  `['Wed', 'Thu', 'Fri'] Fri ['Mon', 'Tue'] ['Tue', 'Fri']`

**B**  `['Wed', 'Thu', 'Fri'] Fri ['Mon', 'Tue', 'Wed'] ['Tue', 'Fri']`

**C**  `['Wed', 'Thu'] Fri ['Mon', 'Tue'] ['Tue', 'Fri']`

**D**  `['Wed', 'Thu', 'Fri'] Sat ['Mon', 'Tue'] ['Tue', 'Fri', 'Sun']`

---

### Question 2 (1 mark)

What will the following code print?

```python
name = "temperature"
print(name[:4].upper() + name[-2:], name.index("e"), name.count("e"), name.replace("e", "")[:3])
```

**A**  `TEMPre 1 3 tmp`

**B**  `TEMPre 1 2 tmp`

**C**  `TEMPre 4 3 tmp`

**D**  `TEMPre 1 3 tem`

---

### Question 3 (1 mark)

What will the following code print?

```python
temps = [21, 25, 19, 25]
temps.remove(25)
last = temps.pop()
temps.insert(1, last)
print(temps, temps.count(25))
```

**A**  `[21, 19, 25] 1`

**B**  `[21, 25, 19] 2`

**C**  `[21, 25, 19] 1`

**D**  `[25, 21, 19] 1`

---

### Question 4 (1 mark)

What will the following code print?

```python
d = {"a": 1, "b": 2}
e = d
e["c"] = 3
f = dict(d)
f["a"] = 100
d.update({"b": 20})
print(d, f["a"], len(e))
```

**A**  `{'a': 100, 'b': 20, 'c': 3} 100 3`

**B**  `{'a': 1, 'b': 2} 100 2`

**C**  `{'a': 1, 'b': 20, 'c': 3} 1 3`

**D**  `{'a': 1, 'b': 20, 'c': 3} 100 3`

---

### Question 5 (1 mark)

Consider the program below. Which of the following statements, placed at the marked position, would cause the program to exit with an error?

```python
value = "3.0"
# ( code WILL go here )
```

**A**  `float(value)`

**B**  `int(3.9)`

**C**  `str(3) + "3"`

**D**  `int(value)`

---

### Question 6 (1 mark)

What will be the output of the following code?

```python
result = ""
for i in range(3):
    for j in range(3):
        if j > i:
            break
        result += str(j)
    result += "|"
print(result)
```

**A**  `012|012|012|`

**B**  `0|01|012|`

**C**  `0|1|2|`

**D**  `0|01|012`

---

### Question 7 (1 mark)

What will be the output of the following code?

```python
readings = [3, 5, 2, 8, 1]
i = len(readings) - 1
total = 0
while i >= 0 and total < 10:
    total += readings[i]
    i -= 1
print(total, i)
```

**A**  `9 2`

**B**  `19 -1`

**C**  `11 2`

**D**  `11 1`

---

### Question 8 (1 mark)

If the missing line is filled in correctly, the program should print how many temperatures in the table are above 15 (for the table below, `3`). Which of the following options is the correct missing code?

```python
data = [[12, 18], [25, 9], [30, 14]]
hot = 0
for row in data:
    for temp in row:
        # ( code WILL go here )
print(hot)
```

**A**
```python
if temp > 15:
    hot = 1
```

**B**
```python
if temp > 15:
    hot += 1
```

**C**
```python
if row > 15:
    hot += 1
```

**D**
```python
if temp > 15:
    hot += temp
```

---

### Question 9 (1 mark)

The dictionary maps each day to its temperature (e.g. `{"Mon": 21, "Tue": 25, "Wed": 19}`). Complete the function so that it returns the day with the highest temperature (`"Tue"` for the example).

```python
def hottest_day(temps):
    best_day = None
    for day in temps:
        # ( code WILL go here )
    return best_day

print(hottest_day({"Mon": 21, "Tue": 25, "Wed": 19}))
```

**A**
```python
if temps[day] > temps[best_day]:
    best_day = day
```

**B**
```python
if temps[day] > best_day:
    best_day = day
```

**C**
```python
if best_day is None or temps[day] > temps[best_day]:
    best_day = day
```

**D**  `best_day = max(temps[day], best_day)`

---

### Question 10 (1 mark)

The file `weather.csv` contains one day per line in the form `day,temperature`:

```text
Mon,21
Tue,25
Wed,19
```

If the missing line is filled in correctly, the program should print the list of temperatures as integers: `[21, 25, 19]`. Which of the following options is the correct missing code?

```python
temps = []
with open("weather.csv") as f:
    for line in f:
        # ( code WILL go here )
print(temps)
```

**A**  `temps.append(line.split(",")[1])`

**B**  `temps.append(int(line))`

**C**  `temps.append(int(line.split(",")[1]))`

**D**  `temps += int(line.split(",")[1])`

---

### Question 11 (1 mark)

What will be printed after the following program is run?

```python
with open("data.txt", "w") as f:
    f.write("1\n2\n3\n")
f = open("data.txt")
first = f.readline()
rest = f.read()
f.close()
print(repr(first), repr(rest))
```

**A**  `'1' '2\n3\n'`

**B**  `'1\n' '1\n2\n3\n'`

**C**  `'1\n2\n3\n' ''`

**D**  `'1\n' '2\n3\n'`

---

### Question 12 (1 mark)

What will be the output of the following code?

```python
def risky(x):
    try:
        print("A", end="")
        y = 10 / x
        print("B", end="")
    except ZeroDivisionError:
        print("C", end="")
    else:
        print("D", end="")
    finally:
        print("E", end="")

risky(2)
risky(0)
print()
```

**A**  `ABCDEACE`

**B**  `ABDEACE`

**C**  `ABEDACE`

**D**  `ABDEAE`

---

### Question 13 (1 mark)

Which exception will be raised when the following code is run?

```python
parts = "3,x,5".split(",")
total = 0
for p in parts:
    total += int(p)
```

**A**  `TypeError`

**B**  `ValueError`

**C**  `IndexError`

**D**  `KeyError`

---

### Question 14 (1 mark)

What will be the output of the following code?

```python
def power(base, exp):
    if exp == 0:
        return 1
    if exp % 2 == 0:
        half = power(base, exp // 2)
        return half * half
    return base * power(base, exp - 1)

print(power(2, 5), power(3, 4))
```

**A**  `10 12`

**B**  `32 81`

**C**  `32 27`

**D**  `16 81`

---

### Question 15 (1 mark)

What will be the output of the following code?

```python
def apply(d, key):
    d[key] = d.get(key, 0) + 1
    d = {}
    d[key] = 99

counts = {"a": 1}
apply(counts, "a")
apply(counts, "b")
print(counts)
```

**A**  `{'a': 99, 'b': 99}`

**B**  `{'a': 1}`

**C**  `{'a': 2, 'b': 1}`

**D**  `{'a': 2, 'b': 1, 'a': 99}`

---

### Question 16 (1 mark)

What will be the output of the following code?

```python
def log(msg, level="INFO", tag=None):
    if tag:
        return level + ":" + tag + ":" + msg
    return level + ":" + msg

print(log("hi"), log("hi", "WARN"), log("hi", tag="net"))
```

**A**  `INFO:hi WARN:hi WARN:net:hi`

**B**  `INFO:hi hi:WARN INFO:net:hi`

**C**  `INFO:hi WARN:hi net:INFO:hi`

**D**  `INFO:hi WARN:hi INFO:net:hi`

---

### Question 17 (1 mark)

What will be the output of the following code?

```python
class Sensor:
    def __init__(self, name):
        self.name = name
        self.readings = []

    def record(self, value):
        self.readings.append(value)

    def average(self):
        if len(self.readings) == 0:
            return 0
        return sum(self.readings) / len(self.readings)

s1 = Sensor("A")
s2 = Sensor("B")
s1.record(10)
s1.record(20)
s2.record(7)
print(s1.average(), s2.average(), Sensor("C").average())
```

**A**  `15.0 7.0 0`

**B**  `15 7 0`

**C**  `15.0 7.0 0.0`

**D**  `10.0 7.0 0`

---

### Question 18 (1 mark)

You're writing a function `running_max(nums)` that returns a list where each element is the largest value seen so far. For example `[3, 1, 4, 1, 5]` returns `[3, 3, 4, 4, 5]`, and `[-3, -1, -5]` returns `[-3, -1, -1]`. Which of the following implementations would have a logic error, based on the above description?

**A**
```python
def running_max(nums):
    result = []
    best = 0
    for n in nums:
        if n > best:
            best = n
        result.append(best)
    return result
```

**B**
```python
def running_max(nums):
    result = []
    best = None
    for n in nums:
        if best is None or n > best:
            best = n
        result.append(best)
    return result
```

**C**
```python
def running_max(nums):
    result = []
    for i in range(len(nums)):
        result.append(max(nums[:i + 1]))
    return result
```

**D**
```python
def running_max(nums):
    result = []
    for i in range(len(nums)):
        if i == 0 or nums[i] > result[i - 1]:
            result.append(nums[i])
        else:
            result.append(result[i - 1])
    return result
```

---

### Question 19 (1 mark)

The function below should return a list of the sums of each pair of neighbouring numbers. For `[1, 2, 3, 4]` it should return `[3, 5, 7]`, but it currently crashes with an IndexError. Which replacement for the marked line fixes the problem (including for lists with 0 or 1 numbers)?

```python
def pair_sums(nums):
    sums = []
    # ( code WILL go here )
        sums.append(nums[i] + nums[i + 1])
    return sums

print(pair_sums([1, 2, 3, 4]))
```

**A**  `for i in range(len(nums) - 1):`

**B**  `for i in range(len(nums) + 1):`

**C**  `for i in range(1, len(nums)):`

**D**  `for i in range(len(nums) - 2):`

---

### Question 20 (1 mark)

What will be the output of the following code?

```python
words = ["b", "a", "b", "c", "a"]
unique = []
for w in words:
    if w not in unique:
        unique.append(w)
print(unique, len(set(words)), sorted(set(words), reverse=True))
```

**A**  `['a', 'b', 'c'] 3 ['c', 'b', 'a']`

**B**  `['b', 'a', 'c'] 5 ['c', 'b', 'a']`

**C**  `['b', 'a', 'c'] 3 ['c', 'b', 'a']`

**D**  `['b', 'a', 'c'] 3 ['a', 'b', 'c']`

---

### Question 21 (3 marks)

Write a program that accepts a file name as a command line argument. Each line of the file has the form `day,temperature` (a whole number). Print the hottest day with its temperature, then the average temperature rounded to 1 decimal place, in the format shown below. Assume the file has at least one line and no ties for the hottest day.

```text
Example: if weather.csv contains
Mon,21
Tue,25
Wed,19

Input: python3 program.py weather.csv
Output:
Hottest: Tue (25)
Average: 21.7
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Each log line is a string in the form `LEVEL: message` (for example `"ERROR: disk full"`). Complete the following function so that it returns a dictionary with the number of lines for each level. Blank lines (empty strings) must be ignored. The order of keys does not matter.

```text
Example:
Input: count_levels(["INFO: ok", "ERROR: disk", "INFO: again", ""])
Return: {'INFO': 2, 'ERROR': 1}
```

```python
def count_levels(lines: list) -> dict:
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
