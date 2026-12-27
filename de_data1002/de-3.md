# DATA1002 – Practice Exam 3

*Chủ đề ngữ cảnh: Giao thông & thời tiết*

**DATA1002 Informatics: Data and Computation** · Exam writing time: 2 hours · Reading time: 10 minutes

- Restricted open book exam: one A4 sheet of handwritten notes (single-sided). No electronic aids.
- **Multiple Choice Questions (30 marks):** Q1–Q15, 2 marks each, only one correct answer. Use the answer sheet at the end of this file.
- **Essay Questions (70 marks):** Q16–Q19 carry 10 marks each; Q20–Q21 (DATA1002 only) carry 15 marks each. Answer in the space provided and put the part number before your answer.
- Total: **100 marks**.

---

## Multiple Choice Questions (30 marks)

### Question 1 (2 marks)

Which statement about data science is most accurate?

**A**  It is only about building faster databases.

**B**  Once a model is trained, human judgement is no longer needed.

**C**  It involves asking good questions, analysing data and interpreting the results in context.

**D**  It can only be applied to numeric data.

---

### Question 2 (2 marks)

An analyst wants to measure household wealth in each suburb but only has electricity usage data, so electricity usage is used instead. What is this called?

**A**  Metadata

**B**  Primary source

**C**  Data cleaning

**D**  Proxy data

---

### Question 3 (2 marks)

Which output is printed by the following Python code?

```python
n = 0

while n < 10:
    n += 3

print(n)
```

**A**  `9`

**B**  `10`

**C**  `12`

**D**  `13`

---

### Question 4 (2 marks)

Which output is printed by the following Python code?

```python
nums = [4, 9, 1, 7]
nums.sort()
print(nums[-1] - nums[0])
```

**A**  `3`

**B**  `8`

**C**  `-3`

**D**  `6`

---

### Question 5 (2 marks)

Which output is printed by the following Python code?

```python
def f(a, b=3):
    return a * b

print(f(2) + f(2, 5))
```

**A**  `16`

**B**  `10`

**C**  `13`

**D**  `25`

---

### Question 6 (2 marks)

Which output is printed by the following Python code?

```python
a = [1, [2, 3]]
b = a.copy()
b[1].append(4)
print(a)
```

**A**  `[1, [2, 3]]`

**B**  `[1, [2, 3], 4]`

**C**  `An error occurs`

**D**  `[1, [2, 3, 4]]`

---

### Question 7 (2 marks)

A meteorologist finds the single highest temperature recorded in the whole dataset. Which aggregation pattern best describes this task?

**A**  Simple aggregation

**B**  Filtered aggregate

**C**  Grouped aggregate

**D**  Sorting only

---

### Question 8 (2 marks)

A transport planner uses a bus timetable from 2019 to plan services in 2026. Which data quality dimension is the main concern?

**A**  Validity

**B**  Timeliness

**C**  Uniqueness

**D**  Consistency

---

### Question 9 (2 marks)

A wide table has one row for each of 4 train stations and 7 columns, one for each day of the week (plus the station column). It is converted to long format with melt(). How many rows does the long table have?

**A**  11

**B**  7

**C**  28

**D**  4

---

### Question 10 (2 marks)

Which chart is most suitable for showing the distribution of trip durations for 5,000 trips?

**A**  Line chart

**B**  Histogram

**C**  Pie chart

**D**  Scatter plot

---

### Question 11 (2 marks)

Which visual channel allows the most accurate comparison of quantitative values?

**A**  Colour hue

**B**  Shape

**C**  Area

**D**  Position on a common scale

---

### Question 12 (2 marks)

A 1-NN model predicting late trains has 100% training accuracy but only 64% test accuracy. What does this suggest?

**A**  Overfitting (high variance)

**B**  Underfitting (high bias)

**C**  The model is well fitted

**D**  The test set is too large

---

### Question 13 (2 marks)

Which practice best supports a team collaborating on analysis code while recording every change and allowing rollback to earlier versions?

**A**  Copying the code to a USB drive each week

**B**  Version control such as Git

**C**  An incremental backup

**D**  A hot standby server

---

### Question 14 (2 marks)

What does the 3-2-1 backup rule recommend?

**A**  3 daily backups, 2 weekly backups and 1 monthly backup

**B**  3 servers in 2 cities managed by 1 administrator

**C**  3 copies of the data, on 2 different types of media, with 1 copy off-site

**D**  3 encrypted files, 2 passwords and 1 key

---

### Question 15 (2 marks)

A model that approves transport concession cards removes the ethnicity column but keeps the home postcode. Why may the model still be biased?

**A**  Postcodes contain too many digits for a model to use.

**B**  Removing any column always increases bias.

**C**  Models can only use numeric columns.

**D**  Postcode can be correlated with ethnicity and act as a proxy for it.

---

## Essay Questions (70 marks)

There are 6 questions in this section. Each question may have parts. Answer all questions in the space provided.

---

### Question 16 (10 marks) – Python programs and charts

#### Part A. Identify syntax errors (3 points)

The program below contains exactly three syntax errors. Each line has a line number. Identify the three incorrect lines. For each error, write the line number and explain the error.

```text
1  stations = {"Central": 120, "Redfern" 80, "Town Hall": 95}
2  busiest = ""
3  highest = 0
4  for name, count in stations.items():
5      if count > highest
6          highest = count
7          busiest = name
8  print("Busiest station: + busiest)
```

**Box A**

| Line number | Error |
|---|---|
|  |  |
|  |  |
|  |  |

#### Part B. Correct a semantic error (3 points)

The following program should find the fastest (smallest) travel time. The program runs, but one line contains a semantic error. **Expected output:** 22

Identify the incorrect line and write the complete corrected line.

```text
1  times = [35, 22, 48, 30]
2  fastest = 0
3  for t in times:
4      if t < fastest:
5          fastest = t
6  print(fastest)
```

**Box B**

| Line number |  |
|---|---|
| Corrected line |  |

#### Part C. Chart display (4 points)

A transport authority records the duration (in minutes) of 15 trips:

12, 15, 18, 22, 25, 25, 28, 30, 31, 35, 38, 41, 45, 52, 60

The reference chart is a **histogram with 5 bins** showing how many trips fall into each duration range. It must display:

- Title: Distribution of Trip Durations
- Horizontal axis: Duration (minutes)
- Vertical axis: Number of trips

Two important statements are missing. Replace the two comment lines with correct Python statements (bring the module in and create the chart).

```python
# Line 1
durations = [12, 15, 18, 22, 25, 25, 28, 30, 31, 35, 38, 41, 45, 52, 60]

# Line 2
plt.title("Distribution of Trip Durations")
plt.xlabel("Duration (minutes)")
plt.ylabel("Number of trips")
plt.show()
```

![Reference chart](images/de-3-q16c.png)

| Missing statement | Your answer |
|---|---|
| # Line 1 |  |
| # Line 2 |  |

---

### Question 17 (10 marks) – Aggregation

A transport authority records the delay (in minutes) of each bus trip:

| Route | 301 | 301 | 301 | 370 | 370 | 412 | 412 | 412 | 412 | 412 | 412 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Delay (min) | 4 | 5 | 6 | 10 | 14 | 2 | 2 | 3 | 2 | 3 | 6 |

#### Part A (2 points)

The authority wants the total delay for route 370 only.

1. Name the aggregation pattern.
2. State the condition and the aggregate used, and give the result.

*Write your answer below:*

```text







```

#### Part B (3 points)

The data is stored in a pandas DataFrame `df` with columns `route` and `delay`.

1. Write one line of pandas code that calculates the average delay for each route. (1.5 points)
2. State the result for each route. (1.5 points)

*Write your answer below:*

```text







```

#### Part C (5 points)

An analyst creates a bar chart using **total delay**:

| Route | 301 | 370 | 412 |
|---|---|---|---|
| Total delay (min) | 15 | 24 | 18 |

The analyst concludes: *Route 301 is the most reliable route because it has the lowest total delay.* Evaluate this conclusion. Calculate the aggregate that should be plotted, state the values of the three bars, and explain why the original chart may give a misleading conclusion.

*Write your answer below:*

```text







```

---

### Question 18 (10 marks) – Data cleaning and integration

A weather service combines daily maximum temperatures from two agencies. The metadata states that valid temperatures are **-10 to 50 °C**. The service also has an authoritative station reference table that gives the location of each station.

**Source A**

| station_id | location | date | temp_c |
|---|---|---|---|
| S1 | Sydney | 2026-01-05 | 31.0 |
| S2 | Penrith | 2026-01-05 | missing |
| S3 | Richmond | 2026-01-05 | -45.0 |

**Source B**

| station_id | location | date | temp_f |
|---|---|---|---|
| S2 | Penrith | 05/01/2026 | 77.0 |
| S4 | Camden | 05/01/2026 | 86.0 |
| S4 | Camden | 05/01/2026 | 86.0 |
| S5 | Parramatta | 05/01/2026 | 82.4 |

The station reference table states that S5 is located in Bankstown.

#### Part A (2 points)

Temperatures are stored in Celsius in one source and Fahrenheit in the other, and the dates use different formats.

1. Which data integration issue does this illustrate? (1 point)
2. What should the Data Scientist do before combining these values? (1 point)

*Write your answer below:*

```text







```

#### Part B (5 points)

Explain how you would deal with each issue before using the combined data for analysis.

1. Source A has a missing temperature for S2 on 5 January, but Source B has 77.0 °F for the same station and date (1 point)
2. Station S3 has a temperature of -45.0 °C (1 point)
3. Station S4 appears twice in Source B for the same date (1 point)
4. Station S5 has location Parramatta but the reference table says Bankstown (1 point)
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

A university research group plans to publish public-transport smart-card records for a study on student travel.

| Field | Card ID | Tap-on time | Tap-on station | Tap-off station | Card type |
|---|---|---|---|---|---|
| Format | 16 digits | Exact to the second | Station name | Station name | Adult / Student / Senior |

The group plans to replace each Card ID with a random number and states: *"The data will then be anonymous and fair."*

#### Part A (2 points)

1. What privacy risk may still remain after the Card ID is replaced? (1 point)
2. Explain why this risk can still occur. (1 point)

*Write your answer below:*

```text







```

#### Part B (4 points)

Before publishing, you decide to use GenAI to help assess the dataset's privacy and fairness.

1. Write a short prompt you would enter into GenAI. Your prompt should examine both privacy and fairness and request useful revisions to the dataset. (3 points)
2. Which 3C role does your prompt assign to GenAI? (1 point)

*Write your answer below:*

```text







```

#### Part C (4 points)

Suppose GenAI reports no privacy or fairness concerns. As the person responsible for the release:

1. Apply **Reflect**. State one issue you should still consider and explain why it matters. (2 points)
2. Apply **Decide**. State what decision you must make and what responsibility you retain. (2 points)

*Write your answer below:*

```text







```

---

### Question 20 (15 marks) – [DATA1002] Machine learning

A transport authority analyses trip data to predict delays. The following questions all refer to this task.

#### Part A (3 points)

Five bus routes P, Q, R, S, T are grouped with agglomerative hierarchical clustering. The dendrogram records these merges:

- P and Q merge at height 0.4
- R and S merge at height 0.9
- T joins {R, S} at height 1.6
- {P, Q} joins {R, S, T} at height 3.2

1. How many clusters are there if the dendrogram is cut at height 1.2? List them. (1 point)
2. How many clusters are there if it is cut at height 2.0? List them. (1 point)
3. Which pair of routes is most similar? Why? (1 point)

*Write your answer below:*

```text







```

#### Part B (3 points)

A k-NN classifier predicts whether a trip will be Late or On time:

| k | Training accuracy | Validation accuracy |
|---|---|---|
| 1 | 100% | 68% |
| 15 | 80% | 79% |
| 101 | 62% | 61% |

1. Which value of k shows overfitting and which shows underfitting? (1.5 points)
2. Which k should be chosen, and how should its final performance be reported? (1.5 points)

*Write your answer below:*

```text







```

#### Part C (9 points)

The authority now wants to predict the **number of minutes** a train will be late.

1. Is this a classification or a regression task? Explain. (1 point)
2. The model reports RMSE = 4.2. What does this mean, and is a lower or higher value better? (2 points)
3. The model has 40 features and is overfitting. Compare L1 (Lasso) and L2 (Ridge) regularisation, and say which one could also help identify the most important features. (3 points)
4. GenAI states: *"Your R² of 0.98 on the training data proves the model will predict next month's delays almost perfectly."* Why should this confident statement not be treated as evidence, and how would you test the claim? (3 points)

*Write your answer below:*

```text







```

---

### Question 21 (15 marks) – [DATA1002] Natural language processing

The transport authority analyses commuter messages posted online and classifies them as Complaint or Not complaint. The following questions all refer to this task.

#### Part A (4.5 points)

Consider the message: *"Trains were delayed AGAIN!!! The delays are getting worse."*

1. What NLP process splits this text into smaller units such as words? (1.5 points)
2. What does stemming try to do to words such as *delayed* and *delays*? (1.5 points)
3. A common preprocessing step converts all text to lowercase and removes punctuation. Give one piece of information that may be lost for this task. (1.5 points)

*Write your answer below:*

```text







```

#### Part B (3 points)

The authority builds a chatbot that receives a commuter's question and produces a written reply.

1. Which NLP component is used to understand the question? (1.5 points)
2. Which NLP component is used to produce the reply? (1.5 points)

*Write your answer below:*

```text







```

#### Part C (7.5 points)

GenAI recommends lemmatisation for all commuter messages and says:

*"Lemmatisation is always better than stemming for every text task."*

1. Write a short prompt asking GenAI to check this recommendation. Ask it to:
   - compare lemmatisation with another suitable approach
   - examine examples where the results may differ
   - explain possible risks or costs
   - recommend what should be tested before choosing.

   (4.5 points)
2. Give one possible problem with relying on this claim and one action you would take before choosing. (3 points)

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
