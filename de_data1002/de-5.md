# DATA1002 – Practice Exam 5

*Chủ đề ngữ cảnh: Ngân hàng & thương mại điện tử*

**DATA1002 Informatics: Data and Computation** · Exam writing time: 2 hours · Reading time: 10 minutes

- Restricted open book exam: one A4 sheet of handwritten notes (single-sided). No electronic aids.
- **Multiple Choice Questions (30 marks):** Q1–Q15, 2 marks each, only one correct answer. Use the answer sheet at the end of this file.
- **Essay Questions (70 marks):** Q16–Q19 carry 10 marks each; Q20–Q21 (DATA1002 only) carry 15 marks each. Answer in the space provided and put the part number before your answer.
- Total: **100 marks**.

---

## Multiple Choice Questions (30 marks)

### Question 1 (2 marks)

After a bank decides to launch a new savings product, its analysts ask: "Did the new product actually increase savings?" What does this show about the data science lifecycle?

**A**  The lifecycle always ends at the Decide stage.

**B**  A decision can raise a new question, so the lifecycle loops.

**C**  Data cleaning is an optional stage.

**D**  Models never need to be updated after deployment.

---

### Question 2 (2 marks)

An online store runs its own survey of customers to collect data for an analysis. What kind of data source is this?

**A**  Secondary source

**B**  Proxy data

**C**  Metadata

**D**  Primary source

---

### Question 3 (2 marks)

Which output is printed by the following Python code?

```python
balance = 100

for amount in [20, -150, 30]:
    if balance + amount < 0:
        continue
    balance += amount

print(balance)
```

**A**  `0`

**B**  `150`

**C**  `100`

**D**  `120`

---

### Question 4 (2 marks)

Which output is printed by the following Python code?

```python
prices = {"apple": 2, "pear": 3}
prices["kiwi"] = 4
prices["apple"] += 1
print(len(prices), prices["apple"])
```

**A**  `2 3`

**B**  `3 2`

**C**  `3 3`

**D**  `4 3`

---

### Question 5 (2 marks)

Which output is printed by the following Python code?

```python
def total(items):
    s = 0
    for x in items:
        s += x

items = [1, 2, 3]
print(total(items))
```

**A**  `6`

**B**  `0`

**C**  `None`

**D**  `An error occurs`

---

### Question 6 (2 marks)

Which output is printed by the following Python code?

```python
values = [3, 8, 1, 9, 4]
print(sorted(values)[1:3])
```

**A**  `[3, 4]`

**B**  `[8, 1]`

**C**  `[1, 3]`

**D**  `[3, 4, 8]`

---

### Question 7 (2 marks)

A pandas DataFrame df has the columns region and sales. Which code calculates the total sales for each region?

**A**  df["sales"].sum()

**B**  df.groupby("sales")["region"].sum()

**C**  df.groupby("region")["sales"].sum()

**D**  df[df["region"]]["sales"].sum()

---

### Question 8 (2 marks)

The same customer ID appears with two different home addresses in two bank tables. Which data quality dimension is violated?

**A**  Consistency

**B**  Timeliness

**C**  Validity

**D**  Completeness

---

### Question 9 (2 marks)

Customer details are moved from every transaction row into a separate customer table keyed by customer_id. What is this called?

**A**  Denormalisation

**B**  Imputation

**C**  Aggregation

**D**  Normalisation

---

### Question 10 (2 marks)

Which of the following is a common way that charts mislead viewers?

**A**  Labelling the axes with units

**B**  Starting the vertical axis of a bar chart well above zero

**C**  Adding a clear legend

**D**  Using a colour-blind-safe palette

---

### Question 11 (2 marks)

Why should colour not be the only way to distinguish categories in a chart?

**A**  Colour-blind viewers and greyscale printouts may not be able to tell the categories apart.

**B**  Colours make charts load more slowly.

**C**  Python cannot draw more than two colours.

**D**  Colour can only be used for quantitative data.

---

### Question 12 (2 marks)

Only 1% of transactions are fraudulent. A model predicts "not fraud" for every transaction. Which statement is correct?

**A**  It has 1% accuracy and 100% recall for fraud.

**B**  It has 99% accuracy but 0% recall for fraud.

**C**  It has 50% accuracy.

**D**  It has 99% precision for fraud.

---

### Question 13 (2 marks)

What is the decimal number 200 in 8-bit binary?

**A**  10101000

**B**  11000100

**C**  11001000

**D**  11101000

---

### Question 14 (2 marks)

What is a main risk of storing customer data with a cloud provider whose servers are in another country?

**A**  Data jurisdiction: the data may be subject to another country's laws.

**B**  Cloud storage cannot store CSV files.

**C**  Cloud storage is always slower than a USB drive.

**D**  Cloud providers never keep backups.

---

### Question 15 (2 marks)

Which privacy technique adds calibrated random noise to query results so that no individual's data can be inferred?

**A**  Pseudonymisation

**B**  Aggregation

**C**  Anonymisation

**D**  Differential privacy

---

## Essay Questions (70 marks)

There are 6 questions in this section. Each question may have parts. Answer all questions in the space provided.

---

### Question 16 (10 marks) – Python programs and charts

#### Part A. Identify syntax errors (3 points)

The program below contains exactly three syntax errors. Each line has a line number. Identify the three incorrect lines. For each error, write the line number and explain the error.

```text
1  transactions = [120, -40, 75, -10]
2  deposits = 0
3  for t in transactions
4      if t > 0:
5      deposits = deposits + t
6  print("Deposits:", deposits)
7  print("Count:" len(transactions))
```

**Box A**

| Line number | Error |
|---|---|
|  |  |
|  |  |
|  |  |

#### Part B. Correct a semantic error (3 points)

The following program should calculate the total amount withdrawn (the negative transactions) as a **positive** number. The program runs, but one line contains a semantic error. **Expected output:** 50

Identify the incorrect line and write the complete corrected line.

```text
1  transactions = [120, -40, 75, -10]
2  withdrawn = 0
3  for t in transactions:
4      if t < 0:
5          withdrawn = withdrawn + t
6  print(withdrawn)
```

**Box B**

| Line number |  |
|---|---|
| Corrected line |  |

#### Part C. Chart display (4 points)

An online store records the number of orders each month.

| Month | Jan | Feb | Mar | Apr | May |
|---|---|---|---|---|---|
| Orders | 320 | 410 | 380 | 450 | 520 |

The reference chart is a **bar chart** with one vertical bar per month. It must display:

- Title: Monthly Online Orders
- Horizontal axis: Month
- Vertical axis: Orders

Two important statements are missing. Replace the two comment lines with correct Python statements (create the bars, and label the vertical axis).

```python
import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May"]
orders = [320, 410, 380, 450, 520]

# Line 1
plt.title("Monthly Online Orders")
plt.xlabel("Month")
# Line 2
plt.show()
```

![Reference chart](images/de-5-q16c.png)

| Missing statement | Your answer |
|---|---|
| # Line 1 |  |
| # Line 2 |  |

---

### Question 17 (10 marks) – Aggregation

An online store records the value of each order (in dollars):

| Category | Books | Books | Books | Electronics | Electronics | Toys | Toys | Toys | Toys |
|---|---|---|---|---|---|---|---|---|---|
| Order value ($) | 20 | 30 | 40 | 400 | 600 | 30 | 45 | 15 | 50 |

#### Part A (2 points)

The store wants the total revenue of each category.

1. Name the aggregation pattern.
2. State the feature used to form the groups and the aggregate applied to each group, and give the three results.

*Write your answer below:*

```text







```

#### Part B (3 points)

A manager wants the revenue from orders **over $35** only, for each category. Name the pattern needed, explain why the condition must be applied before aggregating, and give the result for each category.

*Write your answer below:*

```text







```

#### Part C (5 points)

An analyst creates a chart of the **number of orders** in each category:

| Category | Books | Electronics | Toys |
|---|---|---|---|
| Number of orders | 3 | 2 | 4 |

The analyst concludes: *Toys is our most important category for revenue.* Evaluate this conclusion. Calculate the aggregate that should be plotted, state the values of the three bars, and explain why the original chart may give a misleading conclusion.

*Write your answer below:*

```text







```

---

### Question 18 (10 marks) – Data cleaning and integration

A bank combines transaction records from two systems. The metadata states that a valid single transaction is **0.01 to 10,000 AUD**. The bank also has an authoritative branch reference table that gives the city of each branch.

**Source A**

| txn_id | branch_id | city | amount_aud |
|---|---|---|---|
| X1 | B10 | Sydney | 250.00 |
| X2 | B20 | Melbourne | missing |
| X3 | B10 | Sydney | 25000.00 |

**Source B**

| txn_id | branch | city | amount_cents |
|---|---|---|---|
| X2 | B20 | Melbourne | 8999 |
| X4 | B30 | Brisbane | 4500 |
| X4 | B30 | Brisbane | 4500 |
| X5 | B30 | Perth | 12000 |

The branch reference table states that B30 is in Brisbane.

#### Part A (2 points)

The same amount is stored in dollars in one source and cents in another.

1. Which data integration issue does this illustrate? (1 point)
2. What should the Data Scientist do before combining these values? (1 point)

*Write your answer below:*

```text







```

#### Part B (5 points)

Explain how you would deal with each issue before using the combined data for analysis.

1. Source A has a missing amount for X2, but Source B has 8999 cents for the same transaction (1 point)
2. Transaction X3 has an amount of 25,000 AUD (1 point)
3. Transaction X4 appears twice in Source B (1 point)
4. Transaction X5 is at branch B30 but the city is recorded as Perth (1 point)
5. What should be checked again after the cleaning and integration are completed? (1 point)

*Write your answer below:*

```text







```

#### Part C (3 points)

You want GenAI to help review the cleaning process before the cleaned dataset is produced.

1. Write a short prompt asking GenAI to use the known data rules, recommend the required transformations and validation checks, and identify records that should be flagged rather than automatically changed. (2 points)
2. Which 3C role is GenAI mainly playing in this task? Give one reason. (1 point)

*Your prompt must be specific to this dataset. A general instruction such as "check the data for errors" is not sufficient.*

*Write your answer below:*

```text







```

---

### Question 19 (10 marks) – Privacy, fairness and GenAI

A bank plans to survey customers about their financial wellbeing.

| Question or field | Customer number | Date of birth | Postcode | Gender | Annual income | Stress about money |
|---|---|---|---|---|---|---|
| Draft response | 8 digits | Exact date | Four digits | M/F | Exact dollars | 1 to 5 |

The survey team plans to remove the customer number before analysis and states: *"The responses will then be anonymous and fair."*

#### Part A (2 points)

After the customer number is removed, exact date of birth, postcode, gender and exact income are retained.

1. What privacy risk may still remain, and why? (1 point)
2. Suggest one change to the questionnaire that would reduce this risk. (1 point)

*Write your answer below:*

```text







```

#### Part B (4 points)

Before releasing the survey, you decide to use GenAI to help assess its privacy and fairness.

1. Write a short prompt you would enter into GenAI. Your prompt should examine both privacy and fairness and request useful revisions to the questionnaire. (3 points)
2. Which 3C role does your prompt assign to GenAI? (1 point)

*Write your answer below:*

```text







```

#### Part C (4 points)

Suppose GenAI reports no privacy or fairness concerns. As the person responsible for the survey:

1. Apply **Reflect**. State one issue you should still consider and explain why it matters. (2 points)
2. Apply **Decide**. State what decision you must make and what responsibility you retain. (2 points)

*Write your answer below:*

```text







```

---

### Question 20 (15 marks) – [DATA1002] Machine learning

A bank analyses transactions before building a **fraud detection** model. The following questions all refer to this task.

#### Part A (3 points)

The bank runs k-means (k = 3) twice on the same customer data, using different random initial centroids, and gets two different sets of clusters.

1. Why can this happen? (1.5 points)
2. What should the bank do about it? (1.5 points)

*Write your answer below:*

```text







```

#### Part B (3 points)

Two scaled transactions are p = (2, 3) and q = (5, 7).

1. Calculate the Euclidean distance and the Manhattan distance between p and q. (2 points)
2. If one feature were the transaction amount in dollars (0 to 10,000) and the other the hour of the day (0 to 23), what should be done before calculating distances? (1 point)

*Write your answer below:*

```text







```

#### Part C (9 points)

On 10,000 test transactions (positive class = Fraud), the model gives: TP = 40, FN = 10, FP = 160, TN = 9,790.

1. Calculate accuracy, precision and recall. (3 points)
2. Explain why accuracy is misleading here, and which metric the bank should prioritise if a missed fraud is very costly. (3 points)
3. GenAI suggests: *"Just predict Fraud for every transaction; then recall is 100%, so the model is perfect."* Evaluate this suggestion, and explain how you would choose the model's decision threshold using data. (3 points)

*Write your answer below:*

```text







```

---

### Question 21 (15 marks) – [DATA1002] Natural language processing

A bank analyses customer emails and support chats. The following questions all refer to this task.

#### Part A (4.5 points)

Consider the email: *"I did not receive my refund and I am not happy."*

1. After tokenisation, a standard stop-word list removes words such as *I*, *did*, *not*, *my*, *and*, *am*. Which removed word matters most for sentiment, and why? (1.5 points)
2. What does stemming try to do to words such as *refunded*, *refunding* and *refunds*? (1.5 points)
3. What would lemmatisation produce for *am*, and why may lemmatisation be preferred when preserving word meaning is important? (1.5 points)

*Write your answer below:*

```text







```

#### Part B (3 points)

The bank wants to route each email into Complaint, Enquiry or Compliment. Staff have already labelled 5,000 past emails.

1. Is this a classification or a clustering task? Explain. (1.5 points)
2. When two staff members labelled the same 200 emails, they disagreed on 30% of them. Why does this matter for the model? (1.5 points)

*Write your answer below:*

```text







```

#### Part C (7.5 points)

The bank plans a GenAI chatbot to answer customers' questions about fees. A manager says:

*"The replies are generated by GenAI, so they will always be accurate about our fees."*

1. Write a short prompt asking GenAI to check this claim. Ask it to:
   - compare free-text generation with another suitable approach
   - examine example questions where the answer may be wrong
   - explain possible risks
   - recommend what should be tested before launch.

   (4.5 points)
2. Give one possible problem with the manager's claim and one action you would take before launching the chatbot. (3 points)

*Write your answer below:*

```text







```

---

## Answer sheet (Q1–Q15)

| Q | Answer | Q | Answer |
|---|---|---|---|
| 1 |  | 9 |  |
| 2 |  | 10 |  |
| 3 |  | 11 |  |
| 4 |  | 12 |  |
| 5 |  | 13 |  |
| 6 |  | 14 |  |
| 7 |  | 15 |  |
| 8 |  |  |  |

**END OF EXAMINATION**
