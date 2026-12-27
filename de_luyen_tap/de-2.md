# INFO1110 Foundation – Practice Exam 2

*Chủ đề ngữ cảnh: Trường học & thư viện*

**Section A: Foundation Knowledge begins here. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 45 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
print(type("5" * 2), type(5 * 2.0), type(5 > 2))
```

**A**  `<class 'int'> <class 'float'> <class 'bool'>`

**B**  `<class 'str'> <class 'float'> <class 'bool'>`

**C**  `<class 'str'> <class 'int'> <class 'bool'>`

**D**  `<class 'str'> <class 'float'> <class 'str'>`

---

### Question 2 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. The program takes a two-digit number and prints the number with its digits reversed (e.g. 47 becomes 74). Which of the following is the correct completion?

```python
number = 47
XXX
print(f"Reversed: {ones * 10 + tens}")
```

**A**
```python
tens = number % 10
ones = number // 10
```

**B**
```python
tens = number / 10
ones = number % 10
```

**C**
```python
tens = number % 10
ones = number % 10
```

**D**
```python
tens = number // 10
ones = number % 10
```

---

### Question 3 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. The distance an object falls (in metres) after `time` seconds is given by the formula:

`distance = 0.5 × g × time²`

Which of the following is the correct completion of the calculation?

```python
g = 9.8
time = 3
distance = XXX
print(distance)
```

**A**  `0.5 * g * time ** 2`

**B**  `(0.5 * g * time) ** 2`

**C**  `0.5 * g * 2 ** time`

**D**  `0.5 * (g * time) ** 2`

---

### Question 4 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. The program should prompt the user for a word and a number. It repeats the word that many times and prints the result and its length.

Example output of the program (the values after the prompts are typed by the user):

```text
Enter a word: ha
Enter a count: 3
Repeated: hahaha
Length: 6
```

```python
XXX
print("Repeated:", repeated)
print("Length:", length)
```

**A**
```python
word = input("Enter a word: ")
count = input("Enter a count: ")
repeated = word * count
length = len(repeated)
```

**B**
```python
word = input("Enter a word: ")
count = int(input("Enter a count: "))
repeated = word + count
length = len(repeated)
```

**C**
```python
word = input("Enter a word: ")
count = int(input("Enter a count: "))
repeated = word * count
length = len(repeated)
```

**D**
```python
word = input("Enter a word: ")
count = int(input("Enter a count: "))
repeated = word * count
length = len(word)
```

---

### Question 5 (1 mark)

Which of the following statements will NOT print the text:

```text
Tom's "lucky" number is 7
```

**A**  `print("Tom\'s \"lucky\" number is 7")`

**B**  `print('Tom's \"lucky\" number is 7')`

**C**  `print('Tom\'s \"lucky\" number is 7')`

**D**  `print("Tom's " + '"lucky"' + " number is 7")`

---

### Question 6 (1 mark)

If the missing lines are filled in correctly, the program should print True if ALL numbers in the list are greater than 0, and print False otherwise. For example, if numbers was:
- `[3, 8, 2, 5]` it would output `True`.
- `[3, 8, -2, 5]` or `[4, 0, 6]` it would output `False`.

Which of the following options is the correct missing code?

```python
numbers = [3, 8, -2, 5]
all_positive = True
for number in numbers:
    # ( code WILL go here )
print(all_positive)
```

**A**
```python
if number > 0:
    all_positive = True
```

**B**
```python
if number < 0:
    all_positive = True
```

**C**
```python
if number > 0:
    all_positive = True
else:
    all_positive = False
```

**D**
```python
if number <= 0:
    all_positive = False
```

---

### Question 7 (1 mark)

You are given two lists names and marks that are equal in length. The program should print each student's result: `Distinction` for 90 or above, `Pass` for 50 to 89, and `Fail` for below 50. Which option correctly fills the missing code?

For the lists below the output should be:

```text
Ann: Distinction
Ben: Pass
Cy: Fail
```

```python
names = ["Ann", "Ben", "Cy"]
marks = [92, 61, 45]

i = 0
while i < len(names):
    # ( code WILL go here )
    i = i + 1
```

**A**
```python
if marks[i] >= 90:
    print(f"{names[i]}: Distinction")
elif marks[i] >= 50:
    print(f"{names[i]}: Pass")
else:
    print(f"{names[i]}: Fail")
```

**B**
```python
if marks[i] >= 50:
    print(f"{names[i]}: Pass")
elif marks[i] >= 90:
    print(f"{names[i]}: Distinction")
else:
    print(f"{names[i]}: Fail")
```

**C**
```python
if marks >= 90:
    print(f"{names[i]}: Distinction")
elif marks >= 50:
    print(f"{names[i]}: Pass")
else:
    print(f"{names[i]}: Fail")
```

**D**
```python
if marks[i] > 90:
    print(f"{names[i]}: Distinction")
elif marks[i] > 50:
    print(f"{names[i]}: Pass")
else:
    print(f"{names[i]}: Fail")
```

---

### Question 8 (1 mark)

If the missing line is correctly filled in, the program should print every third number from 3 up to and including 30. The output of the program should be:

`3 6 9 ... 27 30`

where ... is the remaining numbers within the range.

```python
for i in XXX:
    print(i, end=' ')
```

**A**  `range(3, 30, 3)`

**B**  `range(0, 30, 3)`

**C**  `range(3, 31, 3)`

**D**  `range(3, 31)`

---

### Question 9 (1 mark)

The code blocks below have been scrambled. The program should work out the discount in a shop.
- If the customer is a member and the total is more than $100, they get `20% off`
- If the customer is a member and the total is $100 or less, they get `10% off`
- If the customer is not a member and the total is more than $100, they get `5% off`
- If the customer is not a member and the total is $100 or less, there is `no discount`

(`is_member` is a bool.) Which version correctly implements this logic?

**A**
```python
if is_member:
    if total > 100:
        print("10% off")
    else:
        print("20% off")
else:
    if total > 100:
        print("5% off")
    else:
        print("no discount")
```

**B**
```python
if is_member:
    if total > 100:
        print("20% off")
    else:
        print("10% off")
else:
    if total > 100:
        print("5% off")
    else:
        print("no discount")
```

**C**
```python
if not is_member:
    if total > 100:
        print("20% off")
    else:
        print("10% off")
else:
    if total > 100:
        print("5% off")
    else:
        print("no discount")
```

**D**
```python
if total > 100:
    if is_member:
        print("20% off")
    else:
        print("10% off")
else:
    if is_member:
        print("5% off")
    else:
        print("no discount")
```

---

### Question 10 (1 mark)

What will be the output after executing the following code fragment?

```python
level = 7

if level >= 10:
    print("Expert")
if level >= 5:
    print("Skilled")
if level >= 1:
    print("Novice")
else:
    print("Unranked")
```

**A**  `Skilled`

**B**
```python
Expert
Skilled
Novice
```

**C**
```python
Skilled
Novice
Unranked
```

**D**
```python
Skilled
Novice
```

---

### Question 11 (1 mark)

A function named get_fine has already been defined in the program. The function has the following signature:

`get_fine(days_late: int, rate: float) -> float`

If the missing line is filled in correctly, the program should ask the user for the number of days a book is overdue and the daily rate (e.g. 0.25), then use get_fine to calculate the fine. Finally, it should display the fine formatted to two decimal places.

```python
# get_fine defined above
def main():
    days = input('Enter the days overdue: ')
    rate = input('Enter the daily rate: ')
    # ( code WILL go here )
    print(f'The fine is ${result:.2f}')

main()
```

**A**  `result = get_fine(int(days), float(rate))`

**B**  `result = get_fine(days, rate)`

**C**  `result = get_fine(float(days), int(rate))`

**D**  `result = get_fine(rate, days)`

---

### Question 12 (1 mark)

What will be the output after the following code fragment is executed?

```python
def grade(mark: int):
    if mark >= 85:
        return 'HD'
    elif mark >= 75:
        return 'D'
    elif mark >= 65:
        return 'C'
    elif mark >= 50:
        return 'P'
    return 'F'

print(grade(75))
print(grade(64))
print(grade(100))
print(grade(49) + grade(85))
```

**A**
```python
D
C
HD
FHD
```

**B**
```python
D
P
HD
FHD
```

**C**
```python
C
P
HD
FHD
```

**D**
```python
D
P
HD
FD
```

---

### Question 13 (1 mark)

Complete the function so that it returns the area of a trapezoid using the formula:

`area = (a + b) / 2 × h`

```python
# ( code WILL go here )

def main():
    result = trapezoid_area(3.0, 5.0, 4.0)
    print(f'Area: {result:.2f}')

main()
```

**A**
```python
def trapezoid_area(a: float, b: float, h: float):
    return a + b / 2 * h
```

**B**
```python
def trapezoid_area(a: float, b: float, h: float):
    print((a + b) / 2 * h)
```

**C**
```python
def trapezoid_area(a: float, b: float, h: float):
    return (a + b) / 2 * h
```

**D**
```python
def trapezoid_area(a: float, b: float):
    return (a + b) / 2 * h
```

---

### Question 14 (1 mark)

What will be the output after the following code fragment is executed?

```python
def adjust(total: int, tip: int) -> int:
    if tip > 20:
        tip = 20
    total = total + tip
    return total

def main():
    total = 50
    tip = 30
    total = adjust(total, tip)
    print(total, tip)
    print(adjust(10, 5))

main()
```

**A**
```python
70 30
15
```

**B**
```python
70 20
15
```

**C**
```python
50 30
15
```

**D**
```python
70 30
25
```

---

### Question 15 (1 mark)

What will be the output of the program after the following code fragment is executed?

```python
def double(n: int):
    print(f'Doubling {n}')
    return n * 2

def show(n: int):
    result = double(n)
    print(f'Result: {result}')

def main():
    show(4)
    double(10)
    print(double(1))

main()
```

**A**
```python
Doubling 4
Result: 8
Doubling 10
20
Doubling 1
2
```

**B**
```python
Doubling 4
Result: 8
Doubling 10
Doubling 1
```

**C**
```python
Doubling 4
Result: 8
Doubling 10
Doubling 1
Result: 2
```

**D**
```python
Doubling 4
Result: 8
Doubling 10
Doubling 1
2
```

---

### Question 16 (1 mark)

Consider the following program. On which line will an error be reported when you try to run the program:

```python
1  names = ["Ann", "Ben", "Cy"]
2  total = 0
3  for i in range(len(names) + 1):
4      total += len(names[i])
5  print(total)
```

**A**  Line 3 (the range is too large for a for loop)

**B**  Line 4 (names[3] does not exist)

**C**  Line 5 (total cannot be printed after the loop)

**D**  No error will be reported

---

### Question 17 (1 mark)

You're writing a function to work out a parking fee. It should return:
- 0 if the car stays for 1 hour or less
- 5 if it stays for more than 1 hour but no more than 3 hours
- 12 if it stays for more than 3 hours

(Assume hours is a positive whole number.) Which of the following implementations would have a logic error, based on the above problem description?

**A**
```python
def parking_fee(hours):
    if hours < 1:
        return 0
    elif hours < 3:
        return 5
    else:
        return 12
```

**B**
```python
def parking_fee(hours):
    fee = 12
    if hours <= 3:
        fee = 5
    if hours <= 1:
        fee = 0
    return fee
```

**C**
```python
def parking_fee(hours):
    if hours > 3:
        return 12
    elif hours > 1:
        return 5
    else:
        return 0
```

**D**
```python
def parking_fee(hours):
    if hours <= 1:
        return 0
    elif hours <= 3:
        return 5
    else:
        return 12
```

---

### Question 18 (1 mark)

The following program is supposed to add up all the even numbers in a list. You add in line 6 to help debug it. What would be the first thing printed by line 6?

```python
1  nums = [3, 6, 5, 8, 10]
2  total = 0
3  for n in nums:
4      if n % 2 == 0:
5          total += n
6          print(f"Added {n}, total is now {total}")
7  print("Total:", total)
```

**A**  Added 3, total is now 3

**B**  Added 6, total is now 9

**C**  Added 6, total is now 6

**D**  Added 8, total is now 8

---

### Question 19 (1 mark)

You're writing a program to check whether a student ID is valid. A valid ID must be exactly 8 characters long and start with the letter S. Which of the following sets of values would be most useful for testing your program?

**A**  `["S1234567", "S7654321", "S0000000", "S9999999"]`

**B**  `["S123", "S12", "S1", "S"]`

**C**  `["A1234567", "B7654321", "C0000000", "D9999999"]`

**D**  `["S1234567", "S12345", "A1234567", "S123456789"]`

---

### Question 20 (1 mark)

Which of the following inputs would cause this program to exit with an error?

```python
values = XXX
result = 0
for val in values:
    result += int(val)
print(result)
```

**A**  `["1", "2", "3"]`

**B**  `["10", "abc"]`

**C**  `[]`

**D**  `None of these will cause an error`

---

### Question 21 (3 marks)

Write a program that accepts a list of whole numbers as command line arguments and prints the largest and the smallest number on separate lines. Assume at least one number is given.

```text
Example:
Input: python3 program.py 3 7 2 9 4
Output:
Largest: 9
Smallest: 2
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Complete the following function so that it returns a list of the numbers that appear MORE THAN ONCE in the input list. Each duplicated number should appear only once in the result. The order of items in the returned list does not matter.

```text
Example:
Input: find_duplicates([4, 2, 4, 7, 2, 4])
Return: [4, 2]
```

```python
def find_duplicates(numbers: list) -> list:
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
