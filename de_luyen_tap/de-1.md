# INFO1110 Foundation – Practice Exam 1

*Chủ đề ngữ cảnh: Cửa hàng, vé & hóa đơn*

**Section A: Foundation Knowledge begins here. There are 22 total Questions.**

- The multiple-choice questions (Q1–Q20) are worth **1 mark each** and should be answered on the answer sheet at the end of this file.
- The coding questions (Q21–Q22) are worth **3 marks each** and should be answered only in the space provided.
- Total: **26 marks**. Suggested time: 45 minutes.

---

### Question 1 (1 mark)

What will the following code print?

```python
print(type(3 > 2), type(10 // 3), type("7.5"))
```

**A**  `<class 'bool'> <class 'float'> <class 'str'>`

**B**  `<class 'bool'> <class 'int'> <class 'float'>`

**C**  `<class 'int'> <class 'int'> <class 'str'>`

**D**  `<class 'bool'> <class 'int'> <class 'str'>`

---

### Question 2 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. This code calculates how many full hours and how many leftover minutes are in a number of minutes. Which of the following is the correct completion of the calculation?

```python
user_name = "Leia"
total_minutes = 275
XXX
print(f"{user_name} has worked for {hours} hour(s) and {minutes} minute(s)")
```

**A**
```python
hours = total_minutes / 60
minutes = total_minutes % 60
```

**B**
```python
hours = total_minutes // 60
minutes = total_minutes % 60
```

**C**
```python
hours = total_minutes % 60
minutes = total_minutes // 60
```

**D**
```python
hours = total_minutes // 60
minutes = total_minutes / 60
```

---

### Question 3 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. A bacteria colony doubles in size every `doubling_time` hours. The formula for the final count is:

`final_count = initial_count × 2^(hours / doubling_time)`

Which of the following is the correct completion of the calculation?

```python
initial_count = 500
hours = 12
doubling_time = 3
final_count = XXX
print(final_count)
```

**A**  `initial_count * 2 ** hours / doubling_time`

**B**  `(initial_count * 2) ** (hours / doubling_time)`

**C**  `initial_count * 2 ** (hours / doubling_time)`

**D**  `initial_count * (2 * hours / doubling_time)`

---

### Question 4 (1 mark)

Consider the code fragment below. It has a missing piece of code indicated by XXX. The program should prompt the user for the price of an item (which may contain decimals, e.g. 2.50) and the quantity (a whole number), then print the total cost.

Example output of the program (the values after the prompts are typed by the user):

```text
Enter the price: 2.50
Enter the quantity: 4
Total: 10.0
```

```python
XXX
print("Total:", total)
```

**A**
```python
price = float(input("Enter the price: "))
qty = int(input("Enter the quantity: "))
total = price * qty
```

**B**
```python
price = input("Enter the price: ")
qty = input("Enter the quantity: ")
total = price * qty
```

**C**
```python
price = int(input("Enter the price: "))
qty = int(input("Enter the quantity: "))
total = price * qty
```

**D**
```python
price = float(input("Enter the price: "))
qty = float(input("Enter the quantity: "))
total = int(price * qty)
```

---

### Question 5 (1 mark)

Which of the following statements will NOT print the text:

```text
C:\temp\new
```

**A**  `print("C:\\temp\\new")`

**B**  `print('C:\\temp\\new')`

**C**  `print("C:" + "\\" + "temp" + "\\" + "new")`

**D**  `print("C:\temp\new")`

---

### Question 6 (1 mark)

If the missing lines are filled in correctly, the program should print how many scores in the list are above 50. For example, if scores was:
- `[45, 80, 51, 50, 99]` it would output `3` (80, 51 and 99 are above 50).
- `[10, 20]` it would output `0`.

Which of the following options is the correct missing code?

```python
scores = [45, 80, 51, 50, 99]
count = 0
for score in scores:
    # ( code WILL go here )
print(count)
```

**A**
```python
if score >= 50:
    count = count + 1
```

**B**
```python
if score > 50:
    count = score
```

**C**
```python
if score > 50:
    count = count + 1
```

**D**
```python
if score > 50:
    count = count + 1
else:
    count = 0
```

---

### Question 7 (1 mark)

The program should add up the numbers in the list one at a time and stop as soon as the running total reaches 20 or more, then print how many numbers were used. It must also work if the total never reaches 20 (in that case it uses every number). Which option correctly fills the missing condition?

For the list below the output should be: `Used 4 numbers, total = 25`

```python
numbers = [5, 8, 3, 9, 4]
total = 0
i = 0
while XXX:
    total = total + numbers[i]
    i = i + 1
print(f"Used {i} numbers, total = {total}")
```

**A**  `total < 20`

**B**  `total < 20 and i < len(numbers)`

**C**  `total <= 20 or i < len(numbers)`

**D**  `i < len(numbers)`

---

### Question 8 (1 mark)

If the missing line is correctly filled in, the program should print all multiples of 5 between 5 and 100 in descending order. The output of the program should be:

`100 95 90 ... 10 5`

where ... is the remaining multiples of 5 within the range.

```python
for i in XXX:
    print(i, end=' ')
```

**A**  `range(100, 0, -5)`

**B**  `range(100, 5, -5)`

**C**  `range(5, 100, 5)`

**D**  `range(100, 0, 5)`

---

### Question 9 (1 mark)

The code blocks below have been scrambled. The program should work out the price of a cinema ticket.
- If the visitor is under 18 and it is the weekend, the ticket costs $8
- If the visitor is under 18 and it is a weekday, the ticket costs $5
- If the visitor is 18 or over and it is the weekend, the ticket costs $15
- If the visitor is 18 or over and it is a weekday, the ticket costs $12

(`day` is either `"weekend"` or `"weekday"`.) Which version correctly implements this logic?

**A**
```python
if age < 18:
    if day == "weekend":
        print("$8")
    else:
        print("$5")
else:
    if day == "weekend":
        print("$15")
    else:
        print("$12")
```

**B**
```python
if age <= 18:
    if day == "weekend":
        print("$8")
    else:
        print("$5")
else:
    if day == "weekend":
        print("$15")
    else:
        print("$12")
```

**C**
```python
if age < 18:
    if day == "weekend":
        print("$5")
    else:
        print("$8")
else:
    if day == "weekend":
        print("$15")
    else:
        print("$12")
```

**D**
```python
if age >= 18:
    if day == "weekend":
        print("$8")
    else:
        print("$5")
else:
    if day == "weekend":
        print("$15")
    else:
        print("$12")
```

---

### Question 10 (1 mark)

What will be the output after executing the following code fragment?

```python
temperature = 22

if temperature >= 30:
    print("Hot")
elif temperature >= 15:
    print("Warm")
elif temperature >= 20:
    print("Pleasant")
elif temperature >= 10:
    print("Cool")
else:
    print("Cold")
```

**A**  `Hot`

**B**  `Pleasant`

**C**  `Warm`

**D**  `Cool`

---

### Question 11 (1 mark)

A function named calculate_fare has already been defined in the program. The function has the following signature:

`calculate_fare(distance: float, passengers: int) -> float`

If the missing line is filled in correctly, the program should ask the user for the distance in km (which may have decimals, e.g. 3.5) and the number of passengers, then use calculate_fare to compute the fare. Finally, it should display the fare formatted to two decimal places.

```python
# calculate_fare defined above
def main():
    distance = input('Enter the distance in km: ')
    people = input('Enter the number of passengers: ')
    # ( code WILL go here )
    print(f'The fare is ${result:.2f}')

main()
```

**A**  `result = calculate_fare(distance, people)`

**B**  `result = calculate_fare(float(distance), int(people))`

**C**  `result = calculate_fare(int(distance), int(people))`

**D**  `result = calculate_fare(people, distance)`

---

### Question 12 (1 mark)

What will be the output after the following code fragment is executed?

```python
def ticket_price(age: int):
    if age < 5:
        return 0
    elif age < 18:
        return 8
    elif age < 60:
        return 15
    return 10

print(ticket_price(5))
print(ticket_price(17))
print(ticket_price(60))
print(ticket_price(3) + ticket_price(30))
```

**A**
```python
0
8
10
15
```

**B**
```python
8
8
15
15
```

**C**
```python
8
15
10
15
```

**D**
```python
8
8
10
15
```

---

### Question 13 (1 mark)

Complete the function so that it returns the price after a percentage discount using the formula:

`final_price = price × (1 − discount / 100)`

```python
# ( code WILL go here )

def main():
    result = final_price(250.0, 20.0)
    print(f'Final price: {result:.2f}')

main()
```

**A**
```python
def final_price(price: float, discount: float):
    return price * (1 - discount / 100)
```

**B**
```python
def final_price(price: float, discount: float):
    return price * 1 - discount / 100
```

**C**
```python
def final_price(price: float, discount: float):
    print(price * (1 - discount / 100))
```

**D**
```python
def final_price(price: float, discount: float):
    return price * (1 - discount) / 100
```

---

### Question 14 (1 mark)

What will be the output after the following code fragment is executed?

```python
def update(score: int, bonus: int) -> int:
    if bonus > 5:
        bonus = 5
    score = score + bonus
    return score

def main():
    score = 40
    bonus = 9
    new_score = update(score, bonus)
    print(score, bonus, new_score)
    print(update(bonus, 2))

main()
```

**A**
```python
45 5 45
11
```

**B**
```python
40 9 45
11
```

**C**
```python
40 5 45
11
```

**D**
```python
40 9 45
5
```

---

### Question 15 (1 mark)

What will be the output of the program after the following code fragment is executed?

```python
def greet(name: str):
    print(f'Hello, {name}!')

def welcome(name: str):
    print('Welcome aboard')
    greet(name.upper())
    print('Enjoy your stay')

def main():
    guest = 'Mia'
    welcome(guest)
    greet(guest)

main()
```

**A**
```python
Welcome aboard
Hello, MIA!
Hello, Mia!
Enjoy your stay
```

**B**
```python
Welcome aboard
Hello, Mia!
Enjoy your stay
Hello, Mia!
```

**C**
```python
Welcome aboard
Hello, MIA!
Enjoy your stay
Hello, Mia!
```

**D**
```python
Hello, MIA!
Welcome aboard
Enjoy your stay
Hello, Mia!
```

---

### Question 16 (1 mark)

Consider the following program. On which line will an error be reported when you try to run the program:

```python
1  def triple(n: int):
2      return n * 3
3  result = triple(4)
4  print("Result: " + result)
5  print(triple("2"))
```

**A**  Line 2 (n is not yet defined when the multiplication happens)

**B**  Line 3 (triple should print the value instead of returning it)

**C**  Line 4 (a string cannot be joined to an int with +)

**D**  Line 5 (triple expects an int but "2" is a string)

---

### Question 17 (1 mark)

You are writing a function to convert an exam mark (a whole number from 0 to 100) to a grade:
- Fail: below 50
- Pass: 50 to 74
- Distinction: 75 to 89
- High Distinction: 90 or more

Which of the following implementations would have a logic error, based on the above problem description?

**A**
```python
def grade(score):
    if score >= 90:
        return "High Distinction"
    elif score >= 75:
        return "Distinction"
    elif score >= 50:
        return "Pass"
    else:
        return "Fail"
```

**B**
```python
def grade(score):
    result = "Fail"
    if score >= 50:
        result = "Pass"
    if score >= 75:
        result = "Distinction"
    if score >= 90:
        result = "High Distinction"
    return result
```

**C**
```python
def grade(score):
    if score < 50:
        return "Fail"
    elif score < 75:
        return "Pass"
    elif score < 90:
        return "Distinction"
    else:
        return "High Distinction"
```

**D**
```python
def grade(score):
    if score >= 50:
        return "Pass"
    elif score >= 75:
        return "Distinction"
    elif score >= 90:
        return "High Distinction"
    else:
        return "Fail"
```

---

### Question 18 (1 mark)

The following program is supposed to find the smallest price in a list. You add in line 6 to help debug it. What would be the first thing printed by line 6?

```python
1  prices = [12, 7, 15, 3, 9]
2  min_price = 10
3  for p in prices:
4      if p < min_price:
5          min_price = p
6          print(f"New minimum - {p}")
7  print("Minimum:", min_price)
```

**A**  New minimum - 12

**B**  New minimum - 7

**C**  New minimum - 3

**D**  Line 6 is never executed

---

### Question 19 (1 mark)

You're writing a program to check whether a username is valid. A valid username must be between 5 and 10 characters long (inclusive) and must not contain any spaces. Which of the following sets of values would be most useful for testing your program?

**A**  `["hello", "abcdefghijk", "ab", "my name"]`

**B**  `["alice", "carol", "david", "emily"]`

**C**  `["a", "ab", "abc", "abcd"]`

**D**  `["alice", "bobby", "charlie", "dave"]`

---

### Question 20 (1 mark)

Which of the following inputs would cause this program to exit with an error?

```python
values = XXX
total = 0
for val in values:
    total += len(val)
print(total)
```

**A**  `["ab", "cde"]`

**B**  `[]`

**C**  `["hello", 2026]`

**D**  `None of these will cause an error`

---

### Question 21 (3 marks)

Write a program that accepts a list of words as command line arguments and prints the longest word. If there is more than one longest word, print the first one. Assume at least one word is given.

```text
Example:
Input: python3 program.py kiwi banana fig cherry
Output: banana
```

*Write your answer below:*

```python







```

---

### Question 22 (3 marks)

Complete the following function to group words by their first letter. It should return a dictionary where each key is a first letter and each value is a list of the words starting with that letter, in their original order. The order of keys in the returned dictionary does not matter.

```text
Example:
Input: group_by_first_letter(["apple", "avocado", "banana", "blueberry", "cherry"])
Return: {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

```python
def group_by_first_letter(words: list) -> dict:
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
