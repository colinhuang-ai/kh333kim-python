# INFO1110 Foundation – Practice Exam 3

*Chủ đề ngữ cảnh: Game & streaming*

**Section A: Foundation Knowledge begins here. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 45 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
print(type(10 % 3), type(10 / 5), type(str(10)))
```

**A**  `<class 'int'> <class 'float'> <class 'str'>`

**B**  `<class 'int'> <class 'int'> <class 'str'>`

**C**  `<class 'float'> <class 'float'> <class 'int'>`

**D**  `<class 'int'> <class 'float'> <class 'int'>`

---

### Question 2 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. A shop rounds every price (a whole number) to the nearest multiple of 5. Prices ending in 0, 1, 2 round down and prices ending in 3, 4 round up. For example: 47 becomes 45, 48 becomes 50, 52 becomes 50 and 53 becomes 55. Which of the following is the correct completion of the calculation?

```python
price = 48
rounded = XXX
print(rounded)
```

**A**  `price // 5 * 5`

**B**  `(price + 5) // 5 * 5`

**C**  `(price + 2) // 5 * 5`

**D**  `price % 5 * 5`

---

### Question 3 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. The area of a ring (a flat circle with a circular hole in the middle) is:

`area = π × (outer² − inner²)`

Which of the following is the correct completion of the calculation?

```python
pi = 3.14159
outer = 5
inner = 3
area = XXX
print(area)
```

**A**  `pi * outer ** 2 - inner ** 2`

**B**  `pi * (outer - inner) ** 2`

**C**  `(pi * outer - inner) ** 2`

**D**  `pi * (outer ** 2 - inner ** 2)`

---

### Question 4 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. The program should prompt the user to enter 2 numbers. First, it will treat them as text and join them together. Then, it will treat them as numbers and add them.

Example output of the program (the values after the prompts are typed by the user):

```text
Enter the first number: 12
Enter the second number: 30
Joined: 1230
Sum: 42
```

```python
XXX
print("Joined:", joined)
print("Sum:", total)
```

**A**
```python
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
joined = num1 + num2
total = num1 + num2
```

**B**
```python
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
joined = num1 + num2
total = int(num1) + int(num2)
```

**C**
```python
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")
joined = int(num1 + num2)
total = num1 + num2
```

**D**
```python
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
joined = str(num1 + num2)
total = num1 + num2
```

---

### Question 5 (1 mark)

Which of the following statements will NOT print the two lines of text below?

```text
Score: 10
Lives: 3
```

**A**  `print("Score: 10", "Lives: 3")`

**B**  `print("Score: 10\nLives: 3")`

**C**
```python
print("Score: 10")
print("Lives: 3")
```

**D**  `print("Score: 10\n" + "Lives: 3")`

---

### Question 6 (1 mark)

If the missing lines are filled in correctly, the program should print the total of ONLY the numbers in the list that are divisible by 3. For example, if numbers was:
- `[3, 4, 9, 10, 12]` it would output `24`.
- `[1, 2]` it would output `0`.

Which of the following options is the correct missing code?

```python
numbers = [3, 4, 9, 10, 12]
total = 0
for n in numbers:
    # ( code WILL go here )
print(total)
```

**A**
```python
if n % 3 == 0:
    total = n
```

**B**
```python
if n % 3 == 0:
    total = total + n
```

**C**
```python
if n // 3 == 0:
    total = total + n
```

**D**
```python
if n % 3 == 0:
    total = total + 3
```

---

### Question 7 (1 mark)

The program should find the index of the first negative number in the list readings. If there is no negative number, it should stop when i reaches the length of the list. Which option correctly fills the missing condition?

For the list below the output should be: `First negative at index 3`

```python
readings = [4, 9, 2, -1, 8]
i = 0
while XXX:
    i = i + 1
print(f"First negative at index {i}")
```

**A**  `readings[i] >= 0`

**B**  `i < len(readings) or readings[i] >= 0`

**C**  `i < len(readings) and readings[i] >= 0`

**D**  `i < len(readings) and readings[i] < 0`

---

### Question 8 (1 mark)

If the missing line is correctly filled in, the program should print all even numbers from 20 down to 2. The output of the program should be:

`20 18 16 ... 4 2`

where ... is the remaining even numbers within the range.

```python
for i in XXX:
    print(i, end=' ')
```

**A**  `range(20, 2, -2)`

**B**  `range(2, 20, 2)`

**C**  `range(20, 0, 2)`

**D**  `range(20, 1, -2)`

---

### Question 9 (1 mark)

The code blocks below have been scrambled. The program should tell a game player what to do next.
- If the level is 10 or more and the player has a key, print `Open the vault`
- If the level is 10 or more and the player has no key, print `Find a key`
- If the level is below 10 and the player has a key, print `Level up first`
- If the level is below 10 and the player has no key, print `Keep exploring`

(`has_key` is a bool.) Which version correctly implements this logic?

**A**
```python
if level >= 10:
    if has_key:
        print("Find a key")
    else:
        print("Open the vault")
else:
    if has_key:
        print("Level up first")
    else:
        print("Keep exploring")
```

**B**
```python
if has_key:
    if level >= 10:
        print("Open the vault")
    else:
        print("Level up first")
else:
    if level >= 10:
        print("Keep exploring")
    else:
        print("Find a key")
```

**C**
```python
if level >= 10:
    if has_key:
        print("Open the vault")
    else:
        print("Find a key")
else:
    if has_key:
        print("Level up first")
    else:
        print("Keep exploring")
```

**D**
```python
if level < 10:
    if has_key:
        print("Open the vault")
    else:
        print("Find a key")
else:
    if has_key:
        print("Level up first")
    else:
        print("Keep exploring")
```

---

### Question 10 (1 mark)

What will be the output after executing the following code fragment?

```python
lives = 0
coins = 120

if lives > 0 and coins >= 100:
    print("Bonus round")
elif lives > 0 or coins >= 100:
    print("Continue")
else:
    print("Game over")
```

**A**  Continue

**B**  Bonus round

**C**  Game over

**D**  Nothing is printed

---

### Question 11 (1 mark)

A function named convert has already been defined in the program. The function has the following signature:

`convert(amount: float, rate: float) -> float`

If the missing line is filled in correctly, the program should ask the user for an amount of money (e.g. 12.50) and an exchange rate (e.g. 1.5), then use convert to calculate the converted value. Finally, it should display the result formatted to two decimal places.

```python
# convert defined above
def main():
    amount = input('Enter the amount: ')
    rate = input('Enter the exchange rate: ')
    # ( code WILL go here )
    print(f'Converted: {result:.2f}')

main()
```

**A**  `result = convert(amount, rate)`

**B**  `result = convert(int(amount), int(rate))`

**C**  `result = convert(rate, amount)`

**D**  `result = convert(float(amount), float(rate))`

---

### Question 12 (1 mark)

What will be the output after the following code fragment is executed?

```python
def is_even(n: int):
    if n % 2 == 0:
        return True
    return False

def describe(n: int):
    if is_even(n):
        return f'{n} is even'
    return f'{n} is odd'

print(describe(4))
print(describe(7))
print(is_even(10) and is_even(3))
print(describe(0))
```

**A**
```python
4 is even
7 is odd
True
0 is even
```

**B**
```python
4 is even
7 is odd
False
0 is odd
```

**C**
```python
4 is even
7 is odd
False
0 is even
```

**D**
```python
4 is odd
7 is even
False
0 is even
```

---

### Question 13 (1 mark)

Complete the function so that it returns the league points of a team. A team gets 3 points for every win and 1 point for every draw.

```python
# ( code WILL go here )

def main():
    result = points_total(5, 2)
    print(f'Points: {result}')

main()
```

**A**
```python
def points_total(wins: int, draws: int):
    return wins + draws * 3
```

**B**
```python
def points_total(wins: int, draws: int):
    return wins * 3 + draws
```

**C**
```python
def points_total(wins: int, draws: int):
    print(wins * 3 + draws)
```

**D**
```python
def points_total(wins: int, draws: int):
    return (wins + draws) * 3
```

---

### Question 14 (1 mark)

What will be the output after the following code fragment is executed?

```python
def level_up(xp: int, bonus: int) -> int:
    xp = xp + bonus
    bonus = 0
    return xp

def main():
    xp = 100
    bonus = 25
    level_up(xp, bonus)
    print(xp, bonus)
    xp = level_up(xp, bonus)
    print(xp, bonus)

main()
```

**A**
```python
125 0
125 0
```

**B**
```python
125 25
125 25
```

**C**
```python
100 0
125 0
```

**D**
```python
100 25
125 25
```

---

### Question 15 (1 mark)

What will be the output of the program after the following code fragment is executed?

```python
def add_tax(price: float) -> float:
    return price * 1.1

def label(price: float):
    total = add_tax(price)
    print(f'Total: {total:.1f}')

def main():
    label(100)
    label(add_tax(100))

main()
```

**A**
```python
Total: 110.0
Total: 110.0
```

**B**
```python
Total: 110.0
Total: 121.0
```

**C**
```python
Total: 110.0
Total: 220.0
```

**D**
```python
Total: 100.0
Total: 110.0
```

---

### Question 16 (1 mark)

Consider the following program. On which line will an error be reported when you try to run the program:

```python
1  prices = {"tea": 3, "coffee": 4}
2  order = ["tea", "cake"]
3  total = 0
4  for item in order:
5      total += prices[item]
6  print(total)
```

**A**  Line 5 ("cake" is not a key in prices)

**B**  Line 4 (order contains a name that is not a number)

**C**  Line 6 (total cannot be printed because it is changed in the loop)

**D**  Line 1 (a dictionary cannot contain both text and numbers)

---

### Question 17 (1 mark)

You're writing a function to group viewers by age. It should return:
- `child` for ages 0 to 12
- `teen` for ages 13 to 19
- `adult` for ages 20 and over

(Assume age is a non-negative whole number.) Which of the following implementations would have a logic error, based on the above problem description?

**A**
```python
def age_group(age):
    if age <= 12:
        return "child"
    elif age <= 19:
        return "teen"
    else:
        return "adult"
```

**B**
```python
def age_group(age):
    if age >= 20:
        return "adult"
    elif age >= 13:
        return "teen"
    else:
        return "child"
```

**C**
```python
def age_group(age):
    if age < 12:
        return "child"
    elif age < 19:
        return "teen"
    else:
        return "adult"
```

**D**
```python
def age_group(age):
    label = "adult"
    if age < 20:
        label = "teen"
    if age < 13:
        label = "child"
    return label
```

---

### Question 18 (1 mark)

The following program is supposed to find the position of the first number greater than 10 in a list. You add in line 6 to help debug it. What would be the first thing printed by line 6?

```python
1  data = [4, 12, 7, 15]
2  position = -1
3  for i in range(len(data)):
4      if data[i] > 10 and position == -1:
5          position = i
6          print(f"Found at index {i} with value {data[i]}")
7  print("Position:", position)
```

**A**  Found at index 0 with value 4

**B**  Found at index 12 with value 1

**C**  Found at index 3 with value 15

**D**  Found at index 1 with value 12

---

### Question 19 (1 mark)

You're writing a program to check whether a year is a leap year. A year is a leap year if it is divisible by 4, except that years divisible by 100 are NOT leap years unless they are also divisible by 400. Which of the following sets of values would be most useful for testing your program?

**A**  `[2020, 2024, 2028, 2032]`

**B**  `[2024, 2023, 1900, 2000]`

**C**  `[2001, 2002, 2003, 2005]`

**D**  `[1, 2, 3, 4]`

---

### Question 20 (1 mark)

Which of the following inputs would cause this program to exit with an error?

```python
values = XXX
first = values[0]
print(first.upper())
```

**A**  `[]`

**B**  `["hi", 7]`

**C**  `["7"]`

**D**  `None of these will cause an error`

---

### Question 21 (3 marks)

Write a program that accepts a list of whole numbers as command line arguments and prints `True` if the numbers are in strictly increasing order (each number is bigger than the one before it), or `False` otherwise.

```text
Example:
Input: python3 program.py 1 4 6 9
Output: True

Input: python3 program.py 1 4 4 9
Output: False
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Complete the following function so that it counts how many scores fall into each grade band and returns the counts as a dictionary with the keys 'A', 'B' and 'C'. A score of 80 or more is an 'A', a score from 60 to 79 is a 'B', and anything lower is a 'C'. All three keys must always be present, even when the count is 0.

```text
Example:
Input: classify_counts([85, 62, 40, 91, 59])
Return: {'A': 2, 'B': 1, 'C': 2}
```

```python
def classify_counts(scores: list) -> dict:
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
