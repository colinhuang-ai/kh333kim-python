# DATA1002 – Practice Exam 1

*Chủ đề ngữ cảnh: Bán lẻ & quán cà phê*

**DATA1002 Informatics: Data and Computation** · Exam writing time: 2 hours · Reading time: 10 minutes

- Restricted open book exam: one A4 sheet of handwritten notes (single-sided). No electronic aids.
- **Multiple Choice Questions (30 marks):** Q1–Q15, 2 marks each, only one correct answer. Use the answer sheet at the end of this file.
- **Essay Questions (70 marks):** Q16–Q19 carry 10 marks each; Q20–Q21 (DATA1002 only) carry 15 marks each. Answer in the space provided and put the part number before your answer.
- Total: **100 marks**.

---

## Multiple Choice Questions (30 marks)

### Question 1 (2 marks)

During exploration, an analyst finds that some daily sales amounts are negative. What usually happens next in the data science lifecycle?

**A**  The project skips straight to communicating the results.

**B**  The analyst goes back to the cleaning stage to check, fix or flag the values.

**C**  The analyst deletes the whole dataset and collects new data.

**D**  The model is deployed immediately because exploration is finished.

---

### Question 2 (2 marks)

An analyst reads a column called amount as dollars, but it is actually recorded in cents, so every result is 100 times too large. Which of the following would most likely have prevented this mistake?

**A**  Proxy data

**B**  A larger sample

**C**  Metadata

**D**  A bar chart

---

### Question 3 (2 marks)

Which output is printed by the following Python code?

```python
score = 72

if score >= 85:
    grade = "HD"
elif score >= 75:
    grade = "D"
elif score >= 65:
    grade = "CR"
else:
    grade = "P"

print(grade)
```

**A**  `P`

**B**  `CR`

**C**  `D`

**D**  `HD`

---

### Question 4 (2 marks)

Which output is printed by the following Python code?

```python
total = 0

for i in range(2, 9, 3):
    total += i

print(total)
```

**A**  `7`

**B**  `10`

**C**  `15`

**D**  `24`

---

### Question 5 (2 marks)

Which output is printed by the following Python code?

```python
s = "SYDNEY2026"
print(s[2:6])
```

**A**  `DNEY`

**B**  `YDNE`

**C**  `DNEY2`

**D**  `YDNEY`

---

### Question 6 (2 marks)

Which output is printed by the following Python code?

```python
a = [5, 6]
b = a[:]
b.append(7)
print(a)
```

**A**  `[5, 6, 7]`

**B**  `[7, 5, 6]`

**C**  `An error occurs`

**D**  `[5, 6]`

---

### Question 7 (2 marks)

A café calculates its total revenue for each day of the week. Which aggregation pattern best describes this task?

**A**  Grouped aggregate

**B**  Simple aggregation

**C**  Filtered aggregate

**D**  Sorting only

---

### Question 8 (2 marks)

A sales table contains the same order, with the same order ID and the same timestamp, recorded twice. Which data quality dimension is violated?

**A**  Accuracy

**B**  Timeliness

**C**  Completeness

**D**  Uniqueness

---

### Question 9 (2 marks)

A humidity sensor in a store writes -1 whenever it fails to take a reading. What should the analyst do before calculating the average humidity?

**A**  Keep the -1 values because they are valid numbers.

**B**  Replace every -1 with 0 so the average is easier to calculate.

**C**  Multiply the -1 values by -1 so that they become positive.

**D**  Convert -1 to a missing value (NaN), then decide how to handle the missing values.

---

### Question 10 (2 marks)

Which chart is most suitable for showing how the number of customers per day changes over 12 months?

**A**  Line chart

**B**  Pie chart

**C**  Histogram

**D**  Scatter plot

---

### Question 11 (2 marks)

A survey asks customers to rate the service as Poor, Fair, Good or Excellent. How should this attribute be classified?

**A**  Nominal

**B**  Ordinal

**C**  Quantitative (continuous)

**D**  Identifier

---

### Question 12 (2 marks)

How many different values can an 8-bit unsigned integer represent?

**A**  255

**B**  128

**C**  256

**D**  512

---

### Question 13 (2 marks)

A loyalty program replaces customer names with codes such as C0192. A separate, protected key allows authorised staff to link a code back to the customer. What is this technique called?

**A**  Anonymisation

**B**  Pseudonymisation

**C**  Aggregation

**D**  Differential privacy

---

### Question 14 (2 marks)

A retailer wants to divide its customers into groups with similar shopping behaviour. There are no existing labels for these groups. Which method is most suitable?

**A**  k-NN classification

**B**  Linear regression

**C**  Decision tree classification

**D**  k-means clustering

---

### Question 15 (2 marks)

Which requirement describes demographic parity?

**A**  The proportion of people who receive a positive prediction should be similar across groups.

**B**  True positive rates and false positive rates should be similar across groups.

**C**  Each group must have the same number of observations.

**D**  Every person must receive a positive prediction.

---

## Essay Questions (70 marks)

There are 6 questions in this section. Each question may have parts. Answer all questions in the space provided.

---

### Question 16 (10 marks) – Python programs and charts

#### Part A. Identify syntax errors (3 points)

The program below contains exactly three syntax errors. Each line has a line number. Identify the three incorrect lines. For each error, write the line number and explain the error.

```text
1  prices = [3.5, 4.0, 5.5]
2  total = 0
3  for price in prices
4      if price > 4:
5          total = total + price
6      els:
7          total = total + 1
8  print("Total:", total))
```

**Box A**

| Line number | Error |
|---|---|
|  |  |
|  |  |
|  |  |

#### Part B. Correct a semantic error (3 points)

The following program should count how many sales are **at least** 50 dollars. The program runs, but one line contains a semantic error. **Expected output:** 3

Identify the incorrect line and write the complete corrected line.

```text
1  sales = [50, 35, 80, 50, 20]
2  count = 0
3  for sale in sales:
4      if sale > 50:
5          count = count + 1
6  print(count)
```

**Box B**

| Line number |  |
|---|---|
| Corrected line |  |

#### Part C. Chart display (4 points)

A café records how many cups of each drink were sold last week.

| Drink | Latte | Flat white | Cappuccino | Mocha |
|---|---|---|---|---|
| Cups sold | 120 | 95 | 80 | 40 |

The reference chart is a **bar chart** with one vertical bar per drink. It must display:

- Title: Coffee Sales by Drink
- Horizontal axis: Drink
- Vertical axis: Cups sold

Two important statements are missing. Replace the two comment lines with correct Python statements (bring the module in and create the chart).

```python
# Line 1
drinks = ["Latte", "Flat white", "Cappuccino", "Mocha"]
cups = [120, 95, 80, 40]

# Line 2
plt.title("Coffee Sales by Drink")
plt.xlabel("Drink")
plt.ylabel("Cups sold")
plt.show()
```

![Reference chart](images/de-1-q16c.png)

| Missing statement | Your answer |
|---|---|
| # Line 1 |  |
| # Line 2 |  |

---

### Question 17 (10 marks) – Aggregation

A bike-share company records the duration of each trip:

| Station | X | X | X | Y | Y | Z | Z | Z | Z |
|---|---|---|---|---|---|---|---|---|---|
| Duration (min) | 12 | 18 | 15 | 30 | 26 | 8 | 10 | 9 | 13 |

#### Part A (2 points)

The company wants to know the longest single trip that started at each station.

1. Name the aggregation pattern.
2. State the feature used to form the groups and the aggregate applied to each group.

*Write your answer below:*

```text







```

#### Part B (3 points)

A manager only wants to count trips **longer than 10 minutes** at each station. Name the pattern needed, explain why the condition must be applied before aggregating, and give the count for each station.

*Write your answer below:*

```text







```

#### Part C (5 points)

An analyst creates a bar chart of the **number of trips** at each station:

| Station | X | Y | Z |
|---|---|---|---|
| Number of trips | 3 | 2 | 4 |

The analyst concludes: *Station Z is where riders use the bikes for the longest time.* Evaluate this conclusion. Calculate the aggregate that should be plotted, state the values of the three bars, and explain why the original chart may give a misleading conclusion.

*Write your answer below:*

```text







```

---

### Question 18 (10 marks) – Data cleaning and integration

A ride-share company combines trip records from two apps. The metadata states that valid trip distances are **0.5 to 80 km**. The company also has an authoritative suburb and postcode reference table.

**Source A**

| trip_id | suburb | postcode | distance_km |
|---|---|---|---|
| T01 | Glebe | 2037 | 4.2 |
| T02 | Ultimo | 2007 | missing |
| T03 | Newtown | 2042 | 250 |

**Source B**

| trip_id | pickup_suburb | postcode | distance_m |
|---|---|---|---|
| T02 | Ultimo | 2007 | 3500 |
| T04 | Redfern | 2016 | 6100 |
| T04 | Redfern | 2016 | 6100 |
| T05 | Redfern | 2042 | 2800 |

#### Part A (2 points)

The same distance is stored in kilometres in one source and metres in another.

1. Which data integration issue does this illustrate? (1 point)
2. What should the Data Scientist do before combining these values? (1 point)

*Write your answer below:*

```text







```

#### Part B (5 points)

Explain how you would deal with each issue before using the combined data for analysis.

1. Source A has a missing distance for trip T02, but Source B has 3500 m for the same trip (1 point)
2. Trip T03 has a distance of 250 km (1 point)
3. Trip T04 appears twice in Source B (1 point)
4. Trip T05 has suburb Redfern but postcode 2042 (1 point)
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

A city council plans to survey residents about how they use local parks.

| Question or field | Full name | Date of birth | Postcode | Gender | Ethnicity | Park visits per week | Satisfaction with parks |
|---|---|---|---|---|---|---|---|
| Draft response | Free text | Exact date | Four digits | M/F | Free text | Number | 1 to 5 |

The survey team plans to remove Full name before analysis and states: *"The responses will then be anonymous and fair."*

#### Part A (2 points)

After Full name is removed, exact date of birth, postcode, gender and ethnicity are retained.

1. What privacy risk may still remain? (1 point)
2. Explain why this risk can still occur. (1 point)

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

A supermarket analyses customer data before building a model that predicts whether a customer will **Churn** (stop shopping) or **Stay**. The following questions all refer to this task.

#### Part A (3 points)

Before building the model, the supermarket runs k-means to segment customers. Three results have these Silhouette Scores:

| Number of clusters | Silhouette Score |
|---|---|
| 2 | 0.58 |
| 3 | 0.41 |
| 4 | 0.05 |

1. Which number of clusters gives the best result? (1 point)
2. What does a score close to 0 for four clusters suggest? Explain briefly. (2 points)

*Write your answer below:*

```text







```

#### Part B (3 points)

The supermarket uses 3-NN with Euclidean distance on two already-scaled features. Classify the new customer q = (3, 4).

| Customer | (x, y) | Class |
|---|---|---|
| A | (1, 1) | Stay |
| B | (2, 5) | Churn |
| C | (4, 4) | Churn |
| D | (5, 1) | Stay |
| E | (3, 7) | Stay |

1. Calculate the distance from q to each customer. (2 points)
2. What class does 3-NN predict? (1 point)

*Write your answer below:*

```text







```

#### Part C (9 points)

The supermarket compares two decision trees:

| Model | Training accuracy | Test accuracy |
|---|---|---|
| Tree (max depth 20) | 99% | 70% |
| Tree (max depth 4) | 85% | 83% |

The chosen model gives this confusion matrix on 1,000 test customers (positive class = Churn): TP = 60, FP = 40, FN = 20, TN = 880.

1. Which tree is overfitting, and which tree should be used? Give two reasons. (4 points)
2. Calculate accuracy, precision and recall. Explain why accuracy alone may be misleading here. (3 points)
3. GenAI states: *"An accuracy of 94% proves the model is excellent."* Why should this confident statement not be treated as evidence, and what would you check instead? (2 points)

*Write your answer below:*

```text







```

---

### Question 21 (15 marks) – [DATA1002] Natural language processing

The café collects written customer reviews and wants to classify each review as Positive or Negative. The following questions all refer to this task.

#### Part A (4.5 points)

Consider the review: *"The coffee wasn't good but the staff were friendly."*

1. What NLP process splits this text into smaller units such as words? (1.5 points)
2. If stop words such as *the*, *but* and *were* are removed and Bag of Words (BoW) is used, what important information can be lost? (1.5 points)
3. Why may TF-IDF be preferred to raw word counts? (1.5 points)

*Write your answer below:*

```text







```

#### Part B (3 points)

1. Is classifying reviews as Positive or Negative a supervised or unsupervised task? Explain briefly. (1.5 points)
2. The café also wants a system that automatically writes a reply to each review. Which NLP component is used to produce the reply? (1.5 points)

*Write your answer below:*

```text







```

#### Part C (7.5 points)

GenAI recommends removing all stop words, including *not* and *no*, and says:

*"Stop words never affect sentiment, so removing them is always safe."*

1. Write a short prompt asking GenAI to check this recommendation. Ask it to:
   - compare removing all stop words with another suitable approach
   - examine examples where meaning may change
   - explain possible risks
   - recommend what should be tested before choosing.

   (4.5 points)
2. Give one possible problem with removing all stop words and one action you would take before using it on all reviews. (3 points)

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
