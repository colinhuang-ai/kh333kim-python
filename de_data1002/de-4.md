# DATA1002 – Practice Exam 4

*Chủ đề ngữ cảnh: Giáo dục đại học*

**DATA1002 Informatics: Data and Computation** · Exam writing time: 2 hours · Reading time: 10 minutes

- Restricted open book exam: one A4 sheet of handwritten notes (single-sided). No electronic aids.
- **Multiple Choice Questions (30 marks):** Q1–Q15, 2 marks each, only one correct answer. Use the answer sheet at the end of this file.
- **Essay Questions (70 marks):** Q16–Q19 carry 10 marks each; Q20–Q21 (DATA1002 only) carry 15 marks each. Answer in the space provided and put the part number before your answer.
- Total: **100 marks**.

---

## Multiple Choice Questions (30 marks)

### Question 1 (2 marks)

A university deploys a model that automatically sends a support email to every student it flags as at risk of failing. Which stage of the data science lifecycle does this describe?

**A**  Communicate

**B**  Automated response

**C**  Data acquisition

**D**  Explore

---

### Question 2 (2 marks)

Information such as column meanings, units, collection method and licence is best described as:

**A**  Proxy data

**B**  A secondary source

**C**  Metadata

**D**  GIGO

---

### Question 3 (2 marks)

Which output is printed by the following Python code?

```python
marks = {"Ann": 78, "Ben": 64, "Cat": 91}
passed = [n for n, m in marks.items() if m >= 65]
print(passed)
```

**A**  `['Ann', 'Cat']`

**B**  `['Ben']`

**C**  `['Ann', 'Ben', 'Cat']`

**D**  `[78, 91]`

---

### Question 4 (2 marks)

Which output is printed by the following Python code?

```python
s = "data1002"
print(s.upper()[::2])
```

**A**  `AA02`

**B**  `DATA`

**C**  `dt10`

**D**  `DT10`

---

### Question 5 (2 marks)

Which output is printed by the following Python code?

```python
x = 10

def change(x):
    x = x + 5
    return x

y = change(x)
print(x, y)
```

**A**  `15 15`

**B**  `10 15`

**C**  `10 10`

**D**  `15 10`

---

### Question 6 (2 marks)

Which output is printed by the following Python code? (Outputs on separate lines are shown separated by a space.)

```python
try:
    value = int("12a")
    print("A")
except ValueError:
    print("B")
finally:
    print("C")
```

**A**  `A C`

**B**  `A B C`

**C**  `B C`

**D**  `B`

---

### Question 7 (2 marks)

Which line correctly selects students aged 18 to 25 inclusive from a pandas DataFrame df?

**A**  df[df["age"] >= 18 and df["age"] <= 25]

**B**  df[(df["age"] >= 18) & (df["age"] <= 25)]

**C**  df.filter(age >= 18)

**D**  df[(df["age"] > 18) & (df["age"] < 25)]

---

### Question 8 (2 marks)

Why can deleting every row that has a missing value be risky?

**A**  It loses data and can bias the sample if the values are not missing at random.

**B**  It always increases the accuracy of later models.

**C**  pandas cannot delete rows with missing values.

**D**  It creates duplicate records.

---

### Question 9 (2 marks)

Students are given an exam rank: 1st, 2nd, 3rd, and so on. How should this attribute be classified?

**A**  Nominal

**B**  Quantitative

**C**  Ordinal

**D**  Continuous

---

### Question 10 (2 marks)

Which of the following is NOT good practice when communicating results to an audience?

**A**  Explaining unfamiliar terms

**B**  Stating the limitations of the analysis

**C**  Connecting the findings to the audience's goals

**D**  Hiding limitations so the results look stronger

---

### Question 11 (2 marks)

Which chart is most suitable for comparing the average WAM across five faculties?

**A**  Bar chart

**B**  Histogram

**C**  Scatter plot

**D**  Line chart

---

### Question 12 (2 marks)

A plagiarism detector flags assignments. Falsely accusing an honest student is considered very costly. Which metric should be prioritised?

**A**  Recall

**B**  Precision

**C**  Training accuracy

**D**  Number of features

---

### Question 13 (2 marks)

Which output is printed by the following Python code?

```python
print(0.1 + 0.2 == 0.3)
```

**A**  `True`

**B**  `0.3`

**C**  `False`

**D**  `An error occurs`

---

### Question 14 (2 marks)

In a student records system, managers can read all fields, analysts can read but not edit, and interns can only see anonymised fields. Which access control approach is this?

**A**  Differential privacy

**B**  Incremental backup

**C**  Normalisation

**D**  Role-based access control

---

### Question 15 (2 marks)

Which statement best describes informed consent?

**A**  Hiding the purpose of data collection in long terms that nobody reads.

**B**  Collecting the data first and asking for permission later.

**C**  Assuming consent because the data is publicly visible online.

**D**  Telling people what data is collected and how it will be used, and letting them opt out.

---

## Essay Questions (70 marks)

There are 6 questions in this section. Each question may have parts. Answer all questions in the space provided.

---

### Question 16 (10 marks) – Python programs and charts

#### Part A. Identify syntax errors (3 points)

The program below contains exactly three syntax errors. Each line has a line number. Identify the three incorrect lines. For each error, write the line number and explain the error.

```text
1  marks = [55, 72, 48, 90]
2  passed = 0
3  for mark in marks:
4      if mark => 50:
5          passed += 1
6      else
7          print("Fail:", mark)
8  print("Passed:", passed
```

**Box A**

| Line number | Error |
|---|---|
|  |  |
|  |  |
|  |  |

#### Part B. Correct a semantic error (3 points)

The following program should calculate the percentage of students who passed (mark of 50 or more). The program runs, but one line contains a semantic error. **Expected output:** 75.0

Identify the incorrect line and write the complete corrected line.

```text
1  marks = [55, 72, 48, 90]
2  passed = 0
3  for mark in marks:
4      if mark >= 50:
5          passed += 1
6  percent = passed / len(marks) * 10
7  print(percent)
```

**Box B**

| Line number |  |
|---|---|
| Corrected line |  |

#### Part C. Chart display (4 points)

A unit coordinator records the class average for the weekly quiz.

| Week | W1 | W2 | W3 | W4 | W5 |
|---|---|---|---|---|---|
| Average mark | 62 | 66 | 71 | 69 | 75 |

The reference chart is a **line chart with a circle marker at each week**. It must display:

- Title: Weekly Quiz Average
- Horizontal axis: Week
- Vertical axis: Average mark

Two important statements are missing. Replace the two comment lines with correct Python statements (bring the module in and create the chart).

```python
# Line 1
weeks = ["W1", "W2", "W3", "W4", "W5"]
averages = [62, 66, 71, 69, 75]

# Line 2
plt.title("Weekly Quiz Average")
plt.xlabel("Week")
plt.ylabel("Average mark")
plt.show()
```

![Reference chart](images/de-4-q16c.png)

| Missing statement | Your answer |
|---|---|
| # Line 1 |  |
| # Line 2 |  |

---

### Question 17 (10 marks) – Aggregation

A unit records the final marks of students in three tutorials:

| Tutorial | T1 | T1 | T1 | T2 | T2 | T3 | T3 | T3 | T3 |
|---|---|---|---|---|---|---|---|---|---|
| Mark | 65 | 70 | 75 | 40 | 90 | 55 | 60 | 58 | 67 |

#### Part A (2 points)

The coordinator wants to know how many students scored **65 or more** in each tutorial.

1. Name the aggregation pattern.
2. State the condition, the grouping feature and the aggregate, and give the three results.

*Write your answer below:*

```text







```

#### Part B (3 points)

The average mark for T2 is 65 and for T1 is 70. A tutor says: *"T1 and T2 students perform similarly."* Explain what the average hides in T2, and suggest one additional aggregate or chart that would show this.

*Write your answer below:*

```text







```

#### Part C (5 points)

The marks are stored in a pandas DataFrame `df` with columns `tutorial` and `mark`. The coordinator runs `df["mark"].mean()`, gets 64.44, and concludes: *All tutorials perform at about 64%.* Evaluate this conclusion. Write the code that should be used, state the result for each tutorial, and explain why the original calculation may give a misleading conclusion.

*Write your answer below:*

```text







```

---

### Question 18 (10 marks) – Data cleaning and integration

A university combines a **student** dataset with an **enrolment** dataset. During preparation, the following issues are found:

| Issue | Example |
|---|---|
| Missing value | WAM is blank |
| Out of range value | WAM = 112 (valid range 0 to 100) |
| Duplicate record | Same student, unit and semester appear twice |
| Inconsistent attributes | Degree code B123 but degree name recorded as Bachelor of Arts |
| Different formats | Semester written as "semester 1", "S1" and "Sem1" |

The supplied degree reference table states that B123 corresponds to Bachelor of Science.

#### Part A (2 points)

An enrolment record contains unit code DATA9999, but DATA9999 does not occur in the units table.

1. What concept can be used to detect this problem?
2. State the relevant rule that should hold between the two tables.

*Write your answer below:*

```text







```

#### Part B (5 points)

The university wants to analyse average WAM by degree after combining the datasets. Explain how you would deal with the five data quality issues shown in the table before the analysis is performed. State an appropriate action and, where necessary, what information you would use to make the decision.

*Write your answer below:*

```text







```

#### Part C (3 points)

After cleaning and integrating the datasets, GenAI is asked to challenge whether the cleaning decisions could change the reported average WAM for each degree.

1. Which 3C role is GenAI performing?
2. Identify one cleaning or integration decision from this dataset that could change the average WAM.
3. Explain how that decision could change the reported result.

*Write your answer below:*

```text







```

---

### Question 19 (10 marks) – Privacy, fairness and GenAI

A university trains a model to flag students who are **at risk** of failing so they can be offered extra support. It is trained on past student records with the features: postcode, high school attended, gender, first-in-family (Yes/No), and first-semester WAM.

#### Part A (2 points)

To make the model fair, the team removes the gender column.

1. Why may the model still be biased? (1 point)
2. Give one example from the listed features. (1 point)

*Write your answer below:*

```text







```

#### Part B (4 points)

The model is evaluated separately for two groups of students:

| Group | Recall (at-risk students correctly flagged) |
|---|---|
| Domestic | 0.85 |
| International | 0.55 |

1. Which fairness requirement is violated? Explain the consequence for students. (2 points)
2. Suggest two actions to reduce this unfairness. (2 points)

*Write your answer below:*

```text







```

#### Part C (4 points)

GenAI reviews the project and says: *"The model is fair because its overall accuracy is 92%."*

1. Apply **Reflect**. Explain why this claim should not be accepted. (2 points)
2. Apply **Decide**. State what decision you must make and what responsibility you retain. (2 points)

*Write your answer below:*

```text







```

---

### Question 20 (15 marks) – [DATA1002] Machine learning

A university builds models using student data. The following questions all refer to these tasks.

#### Part A (3 points)

For each task, state whether it is supervised classification, supervised regression or unsupervised clustering. (1 point each)

1. Predicting whether a student will Pass or Fail, using past students whose results are known.
2. Grouping students by study habits when no group labels exist.
3. Predicting a student's final mark out of 100.

*Write your answer below:*

```text







```

#### Part B (3 points)

A 3-NN **regression** model predicts a student's final mark. The three nearest past students have final marks 70, 64 and 76.

1. What mark does the model predict? (1.5 points)
2. The features are hours studied per week (0 to 40) and number of LMS logins per semester (0 to 2,000). Why should these features be scaled before computing distances? (1.5 points)

*Write your answer below:*

```text







```

#### Part C (9 points)

The university compares three models for predicting Pass/Fail:

| Model | Training accuracy | Test accuracy |
|---|---|---|
| Decision tree (no depth limit) | 100% | 72% |
| Random forest | 95% | 86% |
| Logistic regression | 80% | 79% |

1. Which model is most suitable for reliable predictions on new students? Give two reasons. (4 points)
2. Explain how k-fold cross-validation could be used to compare these models more reliably. (2 points)
3. GenAI states: *"Random forests can never overfit."* Why should this confident statement not be treated as evidence, and how would you test it? (3 points)

*Write your answer below:*

```text







```

---

### Question 21 (15 marks) – [DATA1002] Natural language processing

A university analyses written student feedback about units. The following questions all refer to this classification task.

#### Part A (4.5 points)

Consider two comments:

- S1: *"lectures are clear"*
- S2: *"lectures are not clear"*

1. Using the vocabulary [are, clear, lectures, not], write the Bag of Words count vector for S1 and S2. (1.5 points)
2. Why could Bag of Words make these comments look very similar even though they have opposite meanings? (1.5 points)
3. Give one text representation that keeps some word context, and explain how it helps here. (1.5 points)

*Write your answer below:*

```text







```

#### Part B (3 points)

The word *unit* appears in every one of the 500 comments.

1. What does the IDF part of TF-IDF measure? (1.5 points)
2. Using IDF = log(N / df), what is the IDF of *unit*, and what does it mean? (1.5 points)

*Write your answer below:*

```text







```

#### Part C (7.5 points)

GenAI says:

*"TF-IDF understands the meaning of words, so 'excellent' and 'outstanding' will be treated as similar."*

1. Write a short prompt asking GenAI to check this claim. Ask it to:
   - compare TF-IDF with another suitable approach
   - examine examples where meaning may be missed
   - explain possible risks
   - recommend what should be tested before choosing.

   (4.5 points)
2. Give one possible problem with accepting this claim and one action you would take before relying on TF-IDF for all comments. (3 points)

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
