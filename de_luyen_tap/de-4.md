# INFO1110 Foundation – Practice Exam 4

*Chủ đề ngữ cảnh: Giao đồ ăn & thể dục*

**Section A: Foundation Knowledge begins here. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 45 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
print(type(True + 1), type(10 / 2), type([1, 2][0]))
```

**A**  `<class 'bool'> <class 'float'> <class 'int'>`

**B**  `<class 'int'> <class 'int'> <class 'int'>`

**C**  `<class 'int'> <class 'float'> <class 'int'>`

**D**  `<class 'bool'> <class 'float'> <class 'list'>`

---

### Question 2 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. A restaurant packs `items` meals into boxes that each hold `capacity` meals. The program should work out how many boxes are needed, including a partly-filled box at the end. For example, 53 meals need 5 boxes and exactly 48 meals need 4 boxes (capacity 12). Which of the following is the correct completion?

```python
items = 53
capacity = 12
boxes = XXX
print(boxes)
```

**A**  `(items + capacity - 1) // capacity`

**B**  `items // capacity`

**C**  `items / capacity`

**D**  `items // capacity + 1`

---

### Question 3 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. The length of the longest side of a right-angled triangle (the hypotenuse) is given by:

`c = √(a² + b²)`

Which of the following is the correct completion of the calculation?

```python
a = 3
b = 4
c = XXX
print(c)
```

**A**  `a ** 2 + b ** 2 ** 0.5`

**B**  `(a ** 2 + b ** 2) ** 0.5`

**C**  `(a + b) ** 2 ** 0.5`

**D**  `a ** 2 + b ** 2 / 2`

---

### Question 4 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. The program should prompt the user for a temperature in Celsius (it may have decimals) and print the Fahrenheit temperature as a whole number (the decimal part is dropped), using `F = C × 9 / 5 + 32`.

Example output of the program (the value after the prompt is typed by the user):

```text
Enter the temperature in Celsius: 36.6
In Fahrenheit: 97
```

```python
XXX
print("In Fahrenheit:", fahrenheit)
```

**A**
```python
celsius = int(input("Enter the temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
```

**B**
```python
celsius = input("Enter the temperature in Celsius: ")
fahrenheit = int(celsius * 9 / 5 + 32)
```

**C**
```python
celsius = float(input("Enter the temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
```

**D**
```python
celsius = float(input("Enter the temperature in Celsius: "))
fahrenheit = int(celsius * 9 / 5 + 32)
```

---

### Question 5 (1 mark)

Which of the following statements will NOT print the text:

```text
1-2-3
```

**A**  `print("1-2-3")`

**B**  `print(1, 2, 3, sep="-")`

**C**  `print(1 - 2 - 3)`

**D**  `print("1", "2", "3", sep="-")`

---

### Question 6 (1 mark)

If the missing lines are filled in correctly, the program should print the FIRST number in the list that is divisible by 7, or -1 if there is no such number. For example, if numbers was:
- `[15, 22, 28, 35]` it would output `28` (not 35).
- `[1, 2]` it would output `-1`.

Which of the following options is the correct missing code?

```python
numbers = [15, 22, 28, 35]
result = -1
for n in numbers:
    # ( code WILL go here )
print(result)
```

**A**
```python
if n % 7 == 0 and result == -1:
    result = n
```

**B**
```python
if n % 7 == 0:
    result = n
```

**C**
```python
if n % 7 == 0 or result == -1:
    result = n
```

**D**
```python
if n // 7 == 0:
    result = n
```

---

### Question 7 (1 mark)

The program should print the sum of the digits of the whole number n. It must work for any positive number, including numbers that contain a 0 digit such as 4031. For n = 4731 the output should be `15`. Which option correctly fills the missing condition?

```python
n = 4731
total = 0
while XXX:
    total = total + n % 10
    n = n // 10
print(total)
```

**A**  `n < 0`

**B**  `n >= 0`

**C**  `n % 10 > 0`

**D**  `n > 0`

---

### Question 8 (1 mark)

If the missing line is correctly filled in, the program should print the numbers from 10 to 100 in steps of 10. The output of the program should be:

`10 20 30 ... 90 100`

where ... is the remaining numbers within the range.

```python
for i in XXX:
    print(i, end=' ')
```

**A**  `range(10, 100, 10)`

**B**  `range(10, 101, 10)`

**C**  `range(0, 100, 10)`

**D**  `range(10, 100)`

---

### Question 9 (1 mark)

The code blocks below have been scrambled. The program should work out the delivery fee for a food order.
- If the order total is $30 or more and the distance is 5 km or less, delivery is `free delivery`
- If the order total is $30 or more and the distance is more than 5 km, the fee is `$3 delivery`
- If the order total is under $30 and the distance is 5 km or less, the fee is `$4 delivery`
- If the order total is under $30 and the distance is more than 5 km, the fee is `$7 delivery`

Which version correctly implements this logic?

**A**
```python
if total >= 30:
    if distance <= 5:
        print("$3 delivery")
    else:
        print("free delivery")
else:
    if distance <= 5:
        print("$4 delivery")
    else:
        print("$7 delivery")
```

**B**
```python
if distance <= 5:
    if total >= 30:
        print("$4 delivery")
    else:
        print("free delivery")
else:
    if total >= 30:
        print("$3 delivery")
    else:
        print("$7 delivery")
```

**C**
```python
if total > 30:
    if distance <= 5:
        print("free delivery")
    else:
        print("$3 delivery")
else:
    if distance <= 5:
        print("$4 delivery")
    else:
        print("$7 delivery")
```

**D**
```python
if total >= 30:
    if distance <= 5:
        print("free delivery")
    else:
        print("$3 delivery")
else:
    if distance <= 5:
        print("$4 delivery")
    else:
        print("$7 delivery")
```

---

### Question 10 (1 mark)

What will be the output after executing the following code fragment?

```python
day = "Sat"
hour = 9

if day == "Sat" or day == "Sun":
    if hour < 8:
        print("Sleeping in")
    elif hour < 12:
        print("Brunch")
    else:
        print("Out and about")
elif hour < 9:
    print("Commuting")
else:
    print("Working")
```

**A**  Sleeping in

**B**  Brunch

**C**  Commuting

**D**  Working

---

### Question 11 (1 mark)

A function named calories_burned has already been defined in the program. The function has the following signature:

`calories_burned(minutes: int, weight: float) -> float`

If the missing line is filled in correctly, the program should ask the user for the exercise time in minutes and the user's weight in kg (which may have decimals, e.g. 70.5), then use calories_burned to calculate the result. Finally, it should display the result formatted to two decimal places.

```python
# calories_burned defined above
def main():
    weight = input('Enter your weight: ')
    minutes = input('Enter the minutes: ')
    # ( code WILL go here )
    print(f'Calories burned: {result:.2f}')

main()
```

**A**  `result = calories_burned(minutes, weight)`

**B**  `result = calories_burned(float(weight), int(minutes))`

**C**  `result = calories_burned(int(minutes), float(weight))`

**D**  `result = calories_burned(int(minutes), int(weight))`

---

### Question 12 (1 mark)

What will be the output after the following code fragment is executed?

```python
def shipping(weight: float) -> float:
    if weight <= 1:
        return 5.0
    elif weight <= 5:
        return 8.0
    elif weight <= 20:
        return 15.0
    return 30.0

print(shipping(1))
print(shipping(5.5))
print(shipping(0))
print(shipping(20) + shipping(21))
```

**A**
```python
5.0
15.0
5.0
45.0
```

**B**
```python
5.0
8.0
5.0
45.0
```

**C**
```python
8.0
15.0
5.0
45.0
```

**D**
```python
5.0
15.0
5.0
30.0
```

---

### Question 13 (1 mark)

Complete the function so that it returns the total of a restaurant bill including a tip. The tip is a percentage of the bill: `total = bill + bill × tip_percent / 100`

```python
# ( code WILL go here )

def main():
    result = total_with_tip(80.0, 15.0)
    print(f'Total: {result:.2f}')

main()
```

**A**
```python
def total_with_tip(bill: float, tip_percent: float):
    return bill + tip_percent / 100
```

**B**
```python
def total_with_tip(bill: float, tip_percent: float):
    return bill * tip_percent / 100
```

**C**
```python
def total_with_tip(bill: float, tip_percent: float):
    print(bill + bill * tip_percent / 100)
```

**D**
```python
def total_with_tip(bill: float, tip_percent: float):
    return bill + bill * tip_percent / 100
```

---

### Question 14 (1 mark)

What will be the output after the following code fragment is executed?

```python
def apply_discount(price: float, percent: float) -> float:
    percent = percent / 100
    price = price - price * percent
    return price

def main():
    price = 200.0
    percent = 10.0
    final = apply_discount(price, percent)
    print(price, percent, final)
    print(apply_discount(final, 50))

main()
```

**A**
```python
180.0 0.1 180.0
90.0
```

**B**
```python
200.0 0.1 180.0
90.0
```

**C**
```python
200.0 10.0 180.0
90.0
```

**D**
```python
200.0 10.0 180.0
100.0
```

---

### Question 15 (1 mark)

What will be the output of the program after the following code fragment is executed?

```python
def step_one(x: int) -> int:
    print('one', x)
    return x + 1

def step_two(x: int) -> int:
    print('two', x)
    return step_one(x) * 2

def main():
    a = step_two(3)
    print('a', a)
    b = step_one(a)
    print('b', b)

main()
```

**A**
```python
two 3
one 3
a 8
one 8
b 9
```

**B**
```python
two 3
one 4
a 8
one 8
b 9
```

**C**
```python
one 3
two 3
a 8
one 8
b 9
```

**D**
```python
two 3
one 3
a 4
one 4
b 5
```

---

### Question 16 (1 mark)

Consider the following program. On which line will an error be reported when you try to run the program:

```python
1  def make_label(name: str):
2      label = "Hello " + name
3  make_label("Sam")
4  print(label)
```

**A**  Line 1 (name is not defined yet)

**B**  Line 2 (a string cannot be joined to another string)

**C**  Line 3 (make_label does not return anything)

**D**  Line 4 (label only exists inside make_label)

---

### Question 17 (1 mark)

You're writing a function to work out a museum ticket price in dollars:
- under 5 years old: 0
- 5 to 15 years old: 5
- 16 to 64 years old: 10
- 65 or older: 6

(Assume age is a non-negative whole number.) Which of the following implementations would have a logic error, based on the above problem description?

**A**
```python
def ticket_price(age):
    if age < 5:
        return 0
    elif age <= 15:
        return 5
    elif age < 65:
        return 10
    else:
        return 6
```

**B**
```python
def ticket_price(age):
    if age < 5:
        return 0
    elif age < 15:
        return 5
    elif age < 65:
        return 10
    else:
        return 6
```

**C**
```python
def ticket_price(age):
    if age >= 5 and age <= 15:
        return 5
    elif age >= 16 and age < 65:
        return 10
    elif age >= 65:
        return 6
    else:
        return 0
```

**D**
```python
def ticket_price(age):
    if age >= 65:
        return 6
    if age >= 16:
        return 10
    if age >= 5:
        return 5
    return 0
```

---

### Question 18 (1 mark)

The following program is supposed to count how many words in a list have more than 3 letters. You add in line 6 to help debug it. What would be the first thing printed by line 6?

```python
1  words = ["sun", "moon", "star", "sky", "galaxy"]
2  count = 0
3  for w in words:
4      if len(w) > 3:
5          count += 1
6          print(f"Counted {w}, count = {count}")
7  print("Total:", count)
```

**A**  Counted moon, count = 1

**B**  Counted sun, count = 1

**C**  Counted galaxy, count = 3

**D**  Counted moon, count = 0

---

### Question 19 (1 mark)

You're writing a program to check whether three side lengths can form a valid triangle. The sides are valid only if all three are greater than 0 and the sum of any two sides is greater than the third side. Which of the following sets of (a, b, c) values would be most useful for testing your program?

**A**  `[(3, 4, 5), (5, 5, 5), (6, 8, 10), (7, 24, 25)]`

**B**  `[(1, 1, 1), (2, 2, 2), (3, 3, 3), (4, 4, 4)]`

**C**  `[(3, 4, 5), (1, 2, 3), (0, 4, 5), (10, 2, 3)]`

**D**  `[(1, 2, 3), (2, 4, 6), (3, 6, 9), (4, 8, 12)]`

---

### Question 20 (1 mark)

Which of the following inputs would cause this program to exit with an error?

```python
values = XXX
total = 0
for v in values:
    total = total + v
print(total)
```

**A**  `[1, 2, 3]`

**B**  `[1.5, 2]`

**C**  `[]`

**D**  `["1", "2"]`

---

### Question 21 (3 marks)

Write a program that accepts a list of words as command line arguments and prints how many of the words are palindromes (a word that reads the same forwards and backwards, e.g. `level`).

```text
Example:
Input: python3 program.py level hello noon world
Output: 2
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Each order is a list of two items: the customer's name and the amount they spent. Complete the following function so that it returns a dictionary with the total amount spent by each customer. The order of keys in the returned dictionary does not matter.

```text
Example:
Input: total_per_customer([["Ann", 10], ["Ben", 5], ["Ann", 7]])
Return: {'Ann': 17, 'Ben': 5}
```

```python
def total_per_customer(orders: list) -> dict:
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
