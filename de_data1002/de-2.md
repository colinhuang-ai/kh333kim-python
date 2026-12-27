# DATA1002 – Practice Exam 2

*Chủ đề ngữ cảnh: Y tế & sức khỏe*

**DATA1002 Informatics: Data and Computation** · Exam writing time: 2 hours · Reading time: 10 minutes

- Restricted open book exam: one A4 sheet of handwritten notes (single-sided). No electronic aids.
- **Multiple Choice Questions (30 marks):** Q1–Q15, 2 marks each, only one correct answer. Use the answer sheet at the end of this file.
- **Essay Questions (70 marks):** Q16–Q19 carry 10 marks each; Q20–Q21 (DATA1002 only) carry 15 marks each. Answer in the space provided and put the part number before your answer.
- Total: **100 marks**.

---

## Multiple Choice Questions (30 marks)

### Question 1 (2 marks)

Which stage of the data science lifecycle involves deciding what data is needed to answer a question and then obtaining it?

**A**  Communicate

**B**  Data acquisition (collect)

**C**  Model

**D**  Decide

---

### Question 2 (2 marks)

A researcher studies hospital admissions using statistics published in a government report. What kind of data source is this?

**A**  Primary source

**B**  Proxy data

**C**  Secondary source

**D**  Metadata

---

### Question 3 (2 marks)

Which output is printed by the following Python code?

```python
temps = [18, 25, 31, 22]
hot = 0

for t in temps:
    if t >= 25:
        hot += 1

print(hot)
```

**A**  `1`

**B**  `2`

**C**  `3`

**D**  `4`

---

### Question 4 (2 marks)

Which output is printed by the following Python code?

```python
x = 7
y = 2
print(x // y, x % y)
```

**A**  `3.5 1`

**B**  `3 2`

**C**  `1 3`

**D**  `3 1`

---

### Question 5 (2 marks)

Which output is printed by the following Python code?

```python
name = "  Data Science  "
print(name.strip().lower())
```

**A**  `data science`

**B**  `Data Science`

**C**  `datascience`

**D**  `DATA SCIENCE`

---

### Question 6 (2 marks)

Which output is printed by the following Python code?

```python
counts = {}

for w in ["a", "b", "a", "c", "a"]:
    counts[w] = counts.get(w, 0) + 1

print(counts["a"])
```

**A**  `1`

**B**  `2`

**C**  `3`

**D**  `5`

---

### Question 7 (2 marks)

A data scientist calculates the average heart rate of patients who are older than 60. Which aggregation pattern best describes this task?

**A**  Simple aggregation

**B**  Filtered aggregate

**C**  Grouped aggregate

**D**  Sorting only

---

### Question 8 (2 marks)

Which principle states that poor-quality input data leads to unreliable output, however good the model is?

**A**  Least privilege

**B**  The 3-2-1 rule

**C**  The bias-variance trade-off

**D**  Garbage In, Garbage Out (GIGO)

---

### Question 9 (2 marks)

A document explains that the column bp_sys means systolic blood pressure, measured in mmHg while the patient is seated. Which artefact provides this further meaning about the attribute?

**A**  Data dictionary

**B**  Schema

**C**  Proxy data

**D**  Histogram

---

### Question 10 (2 marks)

A data scientist presents results to hospital managers who have no statistics background. Which approach is most appropriate?

**A**  Use as many technical terms as possible to sound credible.

**B**  Hide the limitations so that the managers trust the results.

**C**  Explain unfamiliar terms and connect the findings to the managers' goals.

**D**  Show the raw Python code instead of a summary.

---

### Question 11 (2 marks)

Which chart is most suitable for showing the relationship between weekly hours of exercise and resting heart rate for 200 people?

**A**  Pie chart

**B**  Bar chart

**C**  Line chart

**D**  Scatter plot

---

### Question 12 (2 marks)

A bar chart comparing average waiting times in four clinics has a vertical axis that starts at 80 instead of 0. What is the main risk?

**A**  Small differences between the clinics look much larger than they really are.

**B**  The chart becomes safe for colour-blind viewers.

**C**  The bars can no longer be labelled.

**D**  The chart automatically becomes a histogram.

---

### Question 13 (2 marks)

A screening test gives TP = 30, FP = 10, FN = 20, TN = 940. What is its recall?

**A**  0.75

**B**  0.97

**C**  0.60

**D**  0.40

---

### Question 14 (2 marks)

What is the binary number 1010 1111 in hexadecimal?

**A**  0xFA

**B**  0xAF

**C**  0xBF

**D**  0x9F

---

### Question 15 (2 marks)

A disease screening model has a recall of 0.90 for group A and 0.60 for group B. Which statement best describes the fairness concern?

**A**  Group B is larger, so the model is automatically fair.

**B**  The model gives every person a positive prediction.

**C**  Both groups have the same true positive rate, so there is no concern.

**D**  True positive rates differ, so the model misses many more sick people in group B.

---

## Essay Questions (70 marks)

There are 6 questions in this section. Each question may have parts. Answer all questions in the space provided.

---

### Question 16 (10 marks) – Python programs and charts

#### Part A. Identify syntax errors (3 points)

The program below contains exactly three syntax errors. Each line has a line number. Identify the three incorrect lines. For each error, write the line number and explain the error.

```text
1  def average(values)
2      total = 0
3      for v in values:
4          total += v
5      return total / len(values
6  scores = [70, 85 90]
7  print(average(scores))
```

**Box A**

| Line number | Error |
|---|---|
|  |  |
|  |  |
|  |  |

#### Part B. Correct a semantic error (3 points)

The following program should calculate the average number of daily steps. The program runs, but one line contains a semantic error. **Expected output:** 6000.0

Identify the incorrect line and write the complete corrected line.

```text
1  steps = [4000, 6000, 8000]
2  total = 0
3  for s in steps:
4      total = total + s
5  average = total / 2
6  print(average)
```

**Box B**

| Line number |  |
|---|---|
| Corrected line |  |

#### Part C. Chart display (4 points)

A sleep study records each participant's hours of sleep and their reaction time.

| Sleep (hours) | 5 | 6 | 6.5 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| Reaction time (ms) | 420 | 390 | 370 | 350 | 330 | 320 |

The reference chart is a **scatter plot** with one point per participant (no connecting lines). It must display:

- Title: Sleep vs Reaction Time
- Horizontal axis: Sleep (hours)
- Vertical axis: Reaction time (ms)

Two important statements are missing. Replace the two comment lines with correct Python statements (bring the module in and create the chart).

```python
# Line 1
sleep = [5, 6, 6.5, 7, 8, 9]
reaction = [420, 390, 370, 350, 330, 320]

# Line 2
plt.title("Sleep vs Reaction Time")
plt.xlabel("Sleep (hours)")
plt.ylabel("Reaction time (ms)")
plt.show()
```

![Reference chart](images/de-2-q16c.png)

| Missing statement | Your answer |
|---|---|
| # Line 1 |  |
| # Line 2 |  |

---

### Question 17 (10 marks) – Aggregation

A hospital records the length of stay (in days) of recent patients:

| Ward | A | A | A | B | B | B | B | C | C |
|---|---|---|---|---|---|---|---|---|---|
| Length of stay (days) | 2 | 3 | 4 | 1 | 2 | 2 | 15 | 5 | 7 |

#### Part A (2 points)

The hospital wants one average length of stay for each ward.

1. Name the aggregation pattern.
2. State the feature used to form the groups, the aggregate applied to each group, and the three results.

*Write your answer below:*

```text







```

#### Part B (3 points)

A nurse says the average for Ward B does not describe a typical Ward B patient. Explain why, suggest a more suitable aggregate, and calculate it for each ward.

*Write your answer below:*

```text







```

#### Part C (5 points)

An analyst creates a bar chart of the **number of patients** in each ward:

| Ward | A | B | C |
|---|---|---|---|
| Number of patients | 3 | 4 | 2 |

The analyst concludes: *Ward B has the patients who stay in hospital the longest.* Evaluate this conclusion. Calculate the aggregate that should be plotted, state the values of the three bars, and explain why the original chart may give a misleading conclusion.

*Write your answer below:*

```text







```

---

### Question 18 (10 marks) – Data cleaning and integration

A gym combines a **member** dataset with a **class booking** dataset. During preparation, the following issues are found:

| Issue | Example |
|---|---|
| Missing value | Height is blank |
| Out of range value | Age = -4 |
| Duplicate record | Same member, class and date appear twice |
| Inconsistent attributes | Postcode 2000 but suburb recorded as Bondi |
| Different units | Weight 70 (kg) and 154 (lb) |

The supplied postcode reference states that postcode 2000 corresponds to Sydney.

#### Part A (2 points)

A booking contains member ID M777, but M777 does not occur in the member dataset.

1. What concept can be used to detect this problem?
2. State the relevant rule that should hold between the two datasets.

*Write your answer below:*

```text







```

#### Part B (5 points)

The gym wants to analyse class attendance after combining the datasets. Explain how you would deal with the five data quality issues shown in the table before the analysis is performed. State an appropriate action and, where necessary, what information you would use to make the decision.

*Write your answer below:*

```text







```

#### Part C (3 points)

After cleaning and integrating the datasets, GenAI is asked to challenge whether the cleaning decisions could change the reported class attendance rate.

1. Which 3C role is GenAI performing?
2. Identify one cleaning or integration decision from this dataset that could change the attendance rate.
3. Explain how that decision could change the reported result.

*Write your answer below:*

```text







```

---

### Question 19 (10 marks) – Privacy, fairness and GenAI

A hospital plans to release a patient dataset to external researchers. The fields are:

| Field | Name | Date of birth | Postcode | Gender | Diagnosis | Length of stay |
|---|---|---|---|---|---|---|
| Format | Free text | Exact date | Four digits | Free text | Text | Days |

The hospital replaces every name with a code (e.g. P0412) and keeps a separate key so that doctors can link a code back to the patient if follow-up is needed.

#### Part A (2 points)

1. What is this technique called? (1 point)
2. Give one risk that remains after using this technique. (1 point)

*Write your answer below:*

```text







```

#### Part B (4 points)

1. Suggest **two** specific changes to the released fields that would reduce the re-identification risk. (2 points)
2. For one of your changes, explain the trade-off for the researchers. (2 points)

*Write your answer below:*

```text







```

#### Part C (4 points)

A GenAI tool tells the hospital: *"After replacing names with codes, the dataset is fully anonymous and safe to share."*

1. Apply **Reflect**. Explain why this claim should not be accepted, using the fields in this dataset. (2 points)
2. Apply **Decide**. State what decision the hospital must make and what responsibility it retains. (2 points)

*Write your answer below:*

```text







```

---

### Question 20 (15 marks) – [DATA1002] Machine learning

A hospital builds a model to predict whether a patient will be **readmitted** within 30 days. The following questions all refer to this task.

#### Part A (3 points)

Before modelling, the hospital runs one iteration of k-means (k = 2) on five patients with two scaled features:

A(1, 2), B(2, 1), C(6, 5), D(7, 7), E(2, 3). The initial centroids are μ₁ = A(1, 2) and μ₂ = D(7, 7).

1. Assign each point to its nearest centroid using Euclidean distance. (1.5 points)
2. Calculate the new centroids. (1.5 points)

*Write your answer below:*

```text







```

#### Part B (3 points)

The model uses two predictors: age (18 to 95) and annual hospital cost (0 to 250,000 dollars).

1. What problem may occur if a distance-based model uses these values directly? (1 point)
2. Using min-max scaling, calculate the scaled value of age = 56.5. (1 point)
3. Why should the scaler be fitted on the training data only? (1 point)

*Write your answer below:*

```text







```

#### Part C (9 points)

On 1,000 test patients (positive class = Readmitted) the model gives: TP = 45, FN = 15, FP = 90, TN = 850.

1. Calculate recall, precision and accuracy. (3 points)
2. The hospital wants to offer extra follow-up calls to patients likely to be readmitted. Which metric should be prioritised? Explain using the cost of errors. (2 points)
3. GenAI says: *"Always choose the model with the highest accuracy."* Explain why this confident statement should not be treated as evidence, and describe how you would compare two candidate models using data. (4 points)

*Write your answer below:*

```text







```

---

### Question 21 (15 marks) – [DATA1002] Natural language processing

A hospital analyses written patient feedback and classifies each comment as Positive or Negative. The following questions all refer to this task.

#### Part A (4.5 points)

Consider the comment: *"The nurses were caring, but the waiting was terrible and the waits keep getting longer."*

1. What NLP process splits this text into smaller units such as words? (1.5 points)
2. What does stemming try to do to words such as *waiting* and *waits*? (1.5 points)
3. What would lemmatisation produce for *were*, and why may lemmatisation be preferred when preserving word meaning is important? (1.5 points)

*Write your answer below:*

```text







```

#### Part B (3 points)

The word *hospital* appears in almost every comment, while *rude* appears in only a few.

1. Which text representation gives less importance to *hospital* than raw Bag of Words counts? (1.5 points)
2. Explain why this representation gives *hospital* a low weight. (1.5 points)

*Write your answer below:*

```text







```

#### Part C (7.5 points)

GenAI recommends using Bag of Words for all patient comments and says:

*"Word order never matters for patient feedback, so Bag of Words loses no useful information."*

1. Write a short prompt asking GenAI to check this recommendation. Ask it to:
   - compare Bag of Words with another suitable approach
   - examine examples where meaning may change
   - explain possible risks
   - recommend what should be tested before choosing.

   (4.5 points)
2. Give one possible problem with using Bag of Words and one action you would take before using it on all comments. (3 points)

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
