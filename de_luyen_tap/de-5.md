# INFO1110 Foundation – Practice Exam 5

*Chủ đề ngữ cảnh: Du lịch, thời tiết & tài chính*

**Section A: Foundation Knowledge begins here. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 45 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
print(type(int("5") + 2.0), type(str(5) + "2"), type(5 == 5.0))
```

**A**  `<class 'int'> <class 'str'> <class 'bool'>`

**B**  `<class 'float'> <class 'str'> <class 'bool'>`

**C**  `<class 'float'> <class 'int'> <class 'bool'>`

**D**  `<class 'float'> <class 'str'> <class 'int'>`

---

### Question 2 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. A 24-hour clock shows 22 (10 pm). After adding 5 hours the clock should show 3 (3 am). The hour shown on the clock must always stay between 0 and 23. Which of the following is the correct completion?

```python
hour = 22
hours_to_add = 5
new_hour = XXX
print(new_hour)
```

**A**  `(hour + hours_to_add) // 24`

**B**  `(hour + hours_to_add) / 24`

**C**  `(hour + hours_to_add) % 24`

**D**  `hour + hours_to_add % 24`

---

### Question 3 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. A bank pays interest `periods` times per year. The final balance is given by:

`final_balance = principal × (1 + rate / periods) ^ (periods × years)`

Which of the following is the correct completion of the calculation?

```python
principal = 1000
rate = 0.06
periods = 12
years = 5
final_balance = XXX
print(final_balance)
```

**A**  `principal * (1 + rate / periods) ** periods * years`

**B**  `principal * (1 + rate) / periods ** (periods * years)`

**C**  `principal * (1 + rate / periods) ** (periods * years)`

**D**  `(principal * (1 + rate / periods)) ** (periods * years)`

---

### Question 4 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. The program should prompt the user for their name and their birth year, then print how old they will turn in 2030.

Example output of the program (the values after the prompts are typed by the user):

```text
Enter your name: Mai
Enter your birth year: 1998
Mai will be 32 in 2030
```

**A**
```python
name = input("Enter your name: ")
year = int(input("Enter your birth year: "))
print(f"{name} will be {2030 - year} in 2030")
```

**B**
```python
name = input("Enter your name: ")
year = input("Enter your birth year: ")
print(f"{name} will be {2030 - year} in 2030")
```

**C**
```python
name = input("Enter your name: ")
year = int(input("Enter your birth year: "))
print(name + " will be " + (2030 - year) + " in 2030")
```

**D**
```python
name = input("Enter your name: ")
year = int(input("Enter your birth year: "))
print("name will be", 2030 - year, "in 2030")
```

---

### Question 5 (1 mark)

Which of the following statements will NOT print the text:

```text
Total: $5.00
```

**A**  `print(f"Total: ${5:.2f}")`

**B**  `print("Total: $5.00")`

**C**  `print(f"Total: ${5.001:.2f}")`

**D**  `print("Total: $" + str(5.00))`

---

### Question 6 (1 mark)

If the missing lines are filled in correctly, the program should print the number of vowels (a, e, i, o, u) in the text. For example, if text was:
- `"education"` it would output `5`.
- `"rhythm"` it would output `0`.

Which of the following options is the correct missing code?

```python
text = "education"
vowels = "aeiou"
count = 0
for ch in text:
    # ( code WILL go here )
print(count)
```

**A**
```python
if ch == vowels:
    count = count + 1
```

**B**
```python
if ch in vowels:
    count = 1
```

**C**
```python
if ch not in vowels:
    count = count + 1
```

**D**
```python
if ch in vowels:
    count = count + 1
```

---

### Question 7 (1 mark)

An investment grows by 10% every year. The program should print how many whole years it takes for the amount to reach at least double its starting value (2000 or more). Which option correctly fills the missing condition?

The output of the program should be: `8`

```python
amount = 1000
years = 0
while XXX:
    amount = amount * 1.1
    years = years + 1
print(years)
```

**A**  `amount > 2000`

**B**  `amount < 2000`

**C**  `amount != 2000`

**D**  `years < 2000`

---

### Question 8 (1 mark)

If the missing line is correctly filled in, the program should print the numbers from 50 down to 0 in steps of 10. The output of the program should be:

`50 40 30 20 10 0`

```python
for i in XXX:
    print(i, end=' ')
```

**A**  `range(50, -1, -10)`

**B**  `range(50, 0, -10)`

**C**  `range(0, 51, 10)`

**D**  `range(50, 0, 10)`

---

### Question 9 (1 mark)

The code blocks below have been scrambled. The program should suggest what to wear. It is cold when the temperature is below 15.
- If it is raining and cold, print `coat and umbrella`
- If it is raining and not cold, print `umbrella`
- If it is not raining and cold, print `coat`
- If it is not raining and not cold, print `t-shirt`

(`is_raining` is a bool.) Which version correctly implements this logic?

**A**
```python
if is_raining:
    if temp < 15:
        print("coat and umbrella")
    else:
        print("umbrella")
else:
    if temp < 15:
        print("coat")
    else:
        print("t-shirt")
```

**B**
```python
if is_raining:
    if temp <= 15:
        print("coat and umbrella")
    else:
        print("umbrella")
else:
    if temp <= 15:
        print("coat")
    else:
        print("t-shirt")
```

**C**
```python
if not is_raining:
    if temp < 15:
        print("coat and umbrella")
    else:
        print("umbrella")
else:
    if temp < 15:
        print("coat")
    else:
        print("t-shirt")
```

**D**
```python
if is_raining:
    if temp < 15:
        print("umbrella")
    else:
        print("coat and umbrella")
else:
    if temp < 15:
        print("coat")
    else:
        print("t-shirt")
```

---

### Question 10 (1 mark)

What will be the output after executing the following code fragment?

```python
balance = 250
withdraw = 300

if withdraw > balance:
    print("Insufficient funds")
elif withdraw > 200:
    print("Limit exceeded")
else:
    balance -= withdraw
    print(f"New balance: {balance}")
```

**A**  `Limit exceeded`

**B**  `New balance: -50`

**C**  `Insufficient funds`

**D**
```python
Insufficient funds
Limit exceeded
```

---

### Question 11 (1 mark)

A function named get_distance has already been defined in the program. The function has the following signature:

`get_distance(city_a: str, city_b: str) -> int`

If the missing line is filled in correctly, the program should ask the user for the names of two cities, then use get_distance to find the distance between them in order (first city, then second city). Finally, it should display the distance.

```python
# get_distance defined above
def main():
    a = input('Enter the first city: ')
    b = input('Enter the second city: ')
    # ( code WILL go here )
    print(f'The distance is {result} km')

main()
```

**A**  `result = get_distance(int(a), int(b))`

**B**  `result = get_distance(a, b)`

**C**  `result = get_distance(a + b)`

**D**  `result = get_distance(b, a)`

---

### Question 12 (1 mark)

What will be the output after the following code fragment is executed?

```python
def fee(days: int) -> int:
    if days <= 3:
        return 0
    return (days - 3) * 5

print(fee(2))
print(fee(3))
print(fee(10))
print(fee(fee(5)))
```

**A**
```python
0
0
50
10
```

**B**
```python
0
5
35
35
```

**C**
```python
0
0
35
10
```

**D**
```python
0
0
35
35
```

---

### Question 13 (1 mark)

Complete the function so that it returns the average of three numbers.

```python
# ( code WILL go here )

def main():
    result = average(4, 8, 9)
    print(f'Average: {result:.2f}')

main()
```

**A**
```python
def average(a: float, b: float, c: float):
    return a + b + c / 3
```

**B**
```python
def average(a: float, b: float, c: float):
    print((a + b + c) / 3)
```

**C**
```python
def average(a: float, b: float, c: float):
    return (a + b + c) / 3
```

**D**
```python
def average(a: float, b: float):
    return (a + b + c) / 3
```

---

### Question 14 (1 mark)

What will be the output after the following code fragment is executed?

```python
def add_one(n: int):
    n = n + 1
    print('inside', n)

def main():
    n = 5
    add_one(n)
    print('outside', n)
    n = add_one(n)
    print('after', n)

main()
```

**A**
```python
inside 6
outside 6
inside 7
after 7
```

**B**
```python
inside 6
outside 5
inside 6
after None
```

**C**
```python
inside 6
outside 5
inside 6
after 6
```

**D**
```python
inside 6
outside 5
inside 6
after 5
```

---

### Question 15 (1 mark)

What will be the output of the program after the following code fragment is executed?

```python
def show(a: str, b: str):
    print(f'{a}-{b}')

def swap_and_show(a: str, b: str):
    show(b, a)
    show(a, b)

def main():
    x = 'N'
    y = 'S'
    swap_and_show(x, y)
    show(y, x)

main()
```

**A**
```python
N-S
S-N
S-N
```

**B**
```python
S-N
N-S
N-S
```

**C**
```python
N-S
N-S
S-N
```

**D**
```python
S-N
N-S
S-N
```

---

### Question 16 (1 mark)

Consider the following program. On which line will an error be reported when you try to run the program:

```python
1  temps = [21.5, 19.0, 23.5]
2  total = 0
3  for t in temps:
4      total += t
5  average = total / len(temps)
6  print("Average: " + average)
```

**A**  Line 4 (total is an int but t is a float)

**B**  Line 5 (a list cannot be divided)

**C**  Line 6 (a string cannot be joined to a float with +)

**D**  No error will be reported

---

### Question 17 (1 mark)

You're writing a function to decide a tax band from a yearly income (a whole number):
- `none`: income of 10000 or less
- `low`: more than 10000 and up to 40000
- `high`: more than 40000

Which of the following implementations would have a logic error, based on the above problem description?

**A**
```python
def tax_band(income):
    if income > 10000:
        return "low"
    elif income > 40000:
        return "high"
    else:
        return "none"
```

**B**
```python
def tax_band(income):
    if income > 40000:
        return "high"
    elif income > 10000:
        return "low"
    else:
        return "none"
```

**C**
```python
def tax_band(income):
    band = "none"
    if income > 10000:
        band = "low"
    if income > 40000:
        band = "high"
    return band
```

**D**
```python
def tax_band(income):
    if income <= 10000:
        return "none"
    elif income <= 40000:
        return "low"
    else:
        return "high"
```

---

### Question 18 (1 mark)

The following program is supposed to repeatedly halve an even number and otherwise triple it and add one, until it reaches 1. You add in line 9 to help debug it. What would be the first thing printed by line 9?

```python
1  n = 10
2  steps = 0
3  while n > 1:
4      if n % 2 == 0:
5          n = n // 2
6      else:
7          n = 3 * n + 1
8      steps += 1
9      print(f"Step {steps}: n = {n}")
10  print("Done in", steps)
```

**A**  Step 1: n = 10

**B**  Step 1: n = 5

**C**  Step 0: n = 10

**D**  Step 1: n = 16

---

### Question 19 (1 mark)

You're writing a program to check whether a number is a valid percentage: a whole number from 0 to 100 (inclusive). Which of the following sets of values would be most useful for testing your program?

**A**  `[0, 100, -1, 101]`

**B**  `[10, 20, 30, 40]`

**C**  `[50, 60, 70, 80]`

**D**  `[-50, -20, 150, 200]`

---

### Question 20 (1 mark)

Which of the following inputs would cause this program to exit with an error?

```python
values = XXX
largest = values[0]
for v in values:
    if v > largest:
        largest = v
print(largest)
```

**A**  `[5, 2, 9]`

**B**  `[5.5, 2, 9]`

**C**  `[5, "2", 9]`

**D**  `None of these will cause an error`

---

### Question 21 (3 marks)

Write a program that accepts a list of daily temperatures as command line arguments (whole numbers) and prints the number of days on which the temperature was higher than the day before.

```text
Example:
Input: python3 program.py 20 22 21 25 25 30
Output: 3
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Complete the following function to count how many times each word appears in a sentence. Words are separated by spaces. Return the result as a dictionary. The order of keys in the returned dictionary does not matter.

```text
Example:
Input: word_count("the cat and the hat")
Return: {'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
```

```python
def word_count(sentence: str) -> dict:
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
