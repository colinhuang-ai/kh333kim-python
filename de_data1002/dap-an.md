# DATA1002 – Đáp án & hướng dẫn chấm (5 đề luyện tập)

> File dành cho **giảng viên**. Mọi câu MCQ có code và mọi đoạn code ở Q16 đã được chạy thử bằng Python để xác nhận (mỗi câu MCQ chỉ có đúng 1 đáp án đúng; Q16 Part A có đúng 3 dòng lỗi cú pháp, Part B đúng 1 dòng lỗi ngữ nghĩa). Cấu trúc đề bám theo *DATA1x02 Sample Exam 2026* và *A Hint of Exam*.

> Lưu ý về **3C roles**: tài liệu chỉ xác nhận vai trò **Critic** (rà soát, phản biện). Các câu hỏi 3C trong 5 đề đều có đáp án là Critic; giảng viên nên đối chiếu tên đầy đủ của 3 vai trò với slide môn học khi chữa bài.

## Bảng đáp án nhanh (Q1–Q15)

| Q | Đề 1 | Đề 2 | Đề 3 | Đề 4 | Đề 5 |
|---|---|---|---|---|---|
| 1 | B | B | C | B | B |
| 2 | C | C | D | C | D |
| 3 | B | B | C | A | B |
| 4 | C | D | B | D | C |
| 5 | A | A | A | B | C |
| 6 | D | C | D | C | A |
| 7 | A | B | A | B | C |
| 8 | D | D | B | A | A |
| 9 | D | A | C | C | D |
| 10 | A | C | B | D | B |
| 11 | B | D | D | A | A |
| 12 | C | A | A | B | B |
| 13 | B | C | B | C | C |
| 14 | D | B | C | D | A |
| 15 | A | D | D | D | D |

**Thang điểm:** MCQ 2 điểm/câu (30). Q16–Q19: 10 điểm/câu. Q20–Q21: 15 điểm/câu. Tổng 100. Phần tự luận chấm theo ý; chấp nhận cách diễn đạt khác nếu đúng ý.

---

## Đề 1 – Bán lẻ & quán cà phê

### Trắc nghiệm (giải thích)

**Q1 – B.** Vòng đời data science là một vòng lặp: Explore phát hiện lỗi thì quay lại Clean.

**Q2 – C.** Metadata (data about data) mô tả đơn vị, ý nghĩa cột. Thiếu metadata dễ đọc nhầm cents thành dollars.

**Q3 – B.** 72 < 85, 72 < 75, nhưng 72 >= 65 nên nhánh đầu tiên đúng là CR.

**Q4 – C.** range(2, 9, 3) cho 2, 5, 8 (9 không được lấy). 2 + 5 + 8 = 15.

**Q5 – A.** Lấy index 2, 3, 4, 5 (dừng trước 6): D, N, E, Y.

**Q6 – D.** a[:] tạo một list mới (bản sao), nên append vào b không ảnh hưởng a.

**Q7 – A.** Một giá trị tổng cho mỗi nhóm (mỗi ngày) là grouped aggregate.

**Q8 – D.** Bản ghi trùng lặp vi phạm Uniqueness.

**Q9 – D.** -1 là default value = dữ liệu thiếu bị ẩn. Phải đổi sang NaN rồi xử lý như missing data, không để nó kéo lệch trung bình.

**Q10 – A.** Xu hướng theo thời gian dùng line chart.

**Q11 – B.** Các mức có thứ tự rõ ràng nhưng khoảng cách giữa chúng không đo được, nên là Ordinal.

**Q12 – C.** 2^8 = 256 giá trị (từ 0 đến 255). 255 là giá trị lớn nhất, không phải số lượng giá trị.

**Q13 – B.** Thay định danh bằng mã và có khóa để liên kết lại (reversible) là pseudonymisation.

**Q14 – D.** Không có nhãn nên là học không giám sát: k-means clustering. k-NN cần nhãn (supervised).

**Q15 – A.** Demographic parity: tỉ lệ được dự đoán positive giống nhau giữa các nhóm. Phương án B là equalised odds.

### Tự luận – đáp án mẫu

#### Question 16 – Python programs and charts (10 marks)

**Part A. Identify syntax errors (3 points)**

| Line | Error |
|---|---|
| 3 | Missing colon at the end of the `for` statement. Correct: `for price in prices:` |
| 6 | `els` is not a Python keyword. Correct: `else:` |
| 8 | Extra closing parenthesis. Correct: `print("Total:", total)` |

*Marking: 1 mark per correct line + explanation.*

**Part B. Correct a semantic error (3 points)**

Line **4**. Corrected line: `if sale >= 50:`

`>` excludes the two sales equal to 50, so the program prints 1 instead of 3.

**Part C. Chart display (4 points)**

- Line 1: `import matplotlib.pyplot as plt`
- Line 2: `plt.bar(drinks, cups)`

*Marking: 2 marks per line. `plt.plot` loses 1 mark because it draws a line chart, not bars.*

#### Question 17 – Aggregation (10 marks)

**Part A (2 points)**

1. Grouped aggregate.
2. Groups are formed by **Station**; the aggregate applied to each group is **max** of Duration (X = 18, Y = 30, Z = 13).

**Part B (3 points)**

This is a **filtered and grouped aggregate**: first keep only rows with Duration > 10, then count per Station.

The filter must come first because the question is only about long trips; counting all trips would include short trips and answer a different question.

Counts: X = 3 (12, 18, 15), Y = 2 (30, 26), Z = 1 (13 only; 8, 10 and 9 are not > 10).

**Part C (5 points)**

The conclusion is **not supported**. The number of trips measures how *often* a station is used, not how *long* each trip lasts.

The question is about trip length, so the chart should show **average (mean) duration per station**:

- X: (12 + 18 + 15) / 3 = **15** min
- Y: (30 + 26) / 2 = **28** min
- Z: (8 + 10 + 9 + 13) / 4 = **10** min

Z actually has the **shortest** average trip, and Y the longest. The original chart is misleading because it plots an aggregate (count) that does not match the question; a station with many short trips looks "biggest". Also note the sample is very small (2 to 4 trips per station), so the conclusion should be stated with caution.

*Marking: 1 evaluation, 1 correct aggregate (mean), 2 correct values, 1 explanation of why count is misleading.*

#### Question 18 – Data cleaning and integration (10 marks)

**Part A (2 points)**

1. Data format integration (different units/representations for the same attribute).
2. Convert to one common unit and one common schema, e.g. divide distance_m by 1000 and store it as distance_km; also map pickup_suburb to suburb.

**Part B (5 points)**

1. Match T02 across the two sources. After confirming both records are the same trip, convert 3500 m = **3.5 km** and use it to fill the missing value.
2. 250 km is outside the valid range (0.5 to 80 km). **Flag** it and check the original source or metadata. Do not simply change it to 80 or delete it without checking.
3. Check that the two rows are the same real-world trip. If they are exact duplicates, keep **one** record.
4. Check the suburb/postcode pair against the authoritative reference table (2042 is Newtown, Redfern is 2016). Flag the inconsistent pair and correct it only when the correct value can be established.
5. Run the data quality checks again: range checks, duplicate checks and integrity constraints (e.g. unique trip_id, valid suburb/postcode pairs).

**Part C (3 points)**

1. Example prompt:
   - Review these two ride-share trip datasets before integration.
   - Convert distance_m to kilometres and map both sources to one schema (trip_id, suburb, postcode, distance_km).
   - Valid distances are 0.5 to 80 km.
   - Check every suburb and postcode pair against the supplied reference table.
   - Identify duplicate trip IDs and missing values.
   - Recommend the required transformation or validation for each issue.
   - If the correct value cannot be established, flag the record instead of changing it automatically.
2. **Critic.** GenAI is reviewing the proposed cleaning against known rules, identifying risks and questioning changes that cannot be justified from the available evidence.

#### Question 19 – Privacy, fairness and GenAI (10 marks)

**Part A (2 points)**

1. **Re-identification** of individual residents.
2. Date of birth, postcode and gender are quasi-identifiers. Combined (especially with ethnicity), they can single out one person, because few people share the same exact birth date, postcode and gender; they can then be matched with other data such as electoral or social media records.

**Part B (4 points)**

1. Example prompt: "Act as a critical reviewer of this park-usage survey. Fields: full name, exact date of birth, four-digit postcode, gender (M/F only), ethnicity (free text), visits per week and satisfaction (1 to 5). (a) Identify which fields, alone or combined, could re-identify a resident even after the name is removed. (b) Identify fairness problems, such as response options that exclude some people or questions some groups may not answer. (c) For each problem, suggest a revised question, e.g. age band instead of exact date of birth, wider area instead of postcode, inclusive gender options with 'prefer not to say', and say whether each field is needed for the park-usage question at all."

   *Marking: 1 privacy, 1 fairness, 1 specific revisions linked to the fields.*
2. **Critic**: GenAI is asked to challenge and evaluate the draft rather than create the final survey.

**Part C (4 points)**

1. Reflect: "No concerns" is not evidence. I should still consider the re-identification risk from date of birth + postcode + gender (and ethnicity in a small suburb), and whether M/F only excludes some residents. GenAI can miss context such as small local populations or legal requirements, so its answer must be checked against privacy principles and course knowledge.
2. Decide: I must decide whether to release the survey as is or revise it (e.g. collect age bands and wider areas, add inclusive gender options, remove unnecessary fields). The decision and the accountability stay with me/the council, not with GenAI: I am responsible for protecting respondents and for any harm the survey causes.

#### Question 20 – [DATA1002] Machine learning (15 marks)

**Part A (3 points)**

1. **2 clusters** (highest silhouette score, 0.58).
2. A score near 0 means many points lie on or very close to the boundary between clusters: the clusters overlap and are not well separated, so 4 clusters is not a meaningful segmentation.

**Part B (3 points)**

1. A: √(2² + 3²) = √13 ≈ 3.61; B: √(1² + 1²) = √2 ≈ 1.41; C: √(1² + 0²) = 1; D: √(2² + 3²) = √13 ≈ 3.61; E: √(0² + 3²) = 3.
2. The 3 nearest are C (1), B (1.41) and E (3): votes Churn, Churn, Stay → **Churn**.

**Part C (9 points)**

1. The **depth-20 tree is overfitting**: almost perfect on training data (99%) but much worse on new data (70%), so it memorised noise (high variance). Use the **depth-4 tree** because (a) its test accuracy is higher (83% vs 70%), and predicting new customers is what matters; (b) the small train/test gap shows it generalises; (c) a simpler tree is also easier to explain.
2. Accuracy = (60 + 880) / 1000 = **0.94**; Precision = 60 / (60 + 40) = **0.60**; Recall = 60 / (60 + 20) = **0.75**. Only 80 of 1,000 customers churn (8%), so a model that predicts "Stay" for everyone would already get 92% accuracy while catching no churners. With imbalanced classes we must look at precision and recall.
3. GenAI can sound confident without verifying anything, and the claim ignores class imbalance. Check precision, recall and the confusion matrix on held-out test data, and compare against a simple baseline (always "Stay" = 92%).

#### Question 21 – [DATA1002] Natural language processing (15 marks)

**Part A (4.5 points)**

1. **Tokenisation**.
2. BoW ignores word order, and the negation "not" (from *wasn't*) is separated from "good" (or removed as a stop word). The review may then look positive because it contains "good" and "friendly", even though the coffee was criticised.
3. TF-IDF down-weights words that appear in almost every review (e.g. "coffee") and gives more weight to words that are frequent in this review but rare overall, so distinctive words matter more.

**Part B (3 points)**

1. **Supervised** classification: the model learns from reviews that already have the correct labels (Positive/Negative).
2. **Natural Language Generation (NLG)** produces the written reply (Natural Language Understanding interprets the review).

**Part C (7.5 points)**

1. Example prompt: "We are classifying café reviews as Positive or Negative. You recommended removing all stop words, including 'not' and 'no'. (a) Compare this with a custom stop-word list that keeps negation words (or with using bigrams such as 'not good'). (b) Show at least three example reviews, e.g. 'The coffee wasn't good', whose meaning changes after removal. (c) Explain the risks for classification accuracy, especially for negative reviews. (d) Recommend which experiment we should run on a labelled validation set (which metrics, which settings) before choosing an approach."

   *Marking: about 1.1 marks for each of the four required elements, specific to this task.*
2. Problem: removing negations flips meaning, so "not good" becomes "good" and negative reviews may be classified as positive. Action: compare both options (with and without negation words) on a labelled validation set, checking precision/recall for the Negative class, and manually inspect misclassified reviews before applying it to all reviews.

---

## Đề 2 – Y tế & sức khỏe

### Trắc nghiệm (giải thích)

**Q1 – B.** Data acquisition: quyết định cần dữ liệu gì cho mục tiêu và thu thập nó.

**Q2 – C.** Dữ liệu do người khác thu thập rồi công bố (báo cáo chính phủ) là secondary source.

**Q3 – B.** Chỉ 25 và 31 thỏa t >= 25, nên hot = 2.

**Q4 – D.** 7 // 2 = 3 (chia lấy phần nguyên), 7 % 2 = 1 (phần dư).

**Q5 – A.** strip() bỏ khoảng trắng hai đầu (không bỏ khoảng trắng ở giữa), lower() đổi thành chữ thường.

**Q6 – C.** Mẫu counter với get(w, 0): 'a' xuất hiện 3 lần.

**Q7 – B.** Chỉ tính trên các bản ghi thỏa điều kiện (tuổi > 60) rồi ra một giá trị: filtered aggregate.

**Q8 – D.** GIGO: dữ liệu đầu vào kém thì kết quả không đáng tin, dù mô hình tốt.

**Q9 – A.** Schema chỉ mô tả tên trường, kiểu và cách sắp xếp; data dictionary giải thích thêm ý nghĩa, đơn vị, cách đo.

**Q10 – C.** Giao tiếp tốt: biết khán giả bắt đầu từ đâu, giải thích thuật ngữ, gắn với mục tiêu của họ, nêu rõ giới hạn.

**Q11 – D.** Quan hệ giữa hai biến số dùng scatter plot.

**Q12 – A.** Trục y bị cắt (truncated) làm phóng đại khác biệt nhỏ, là một kiểu biểu đồ gây hiểu lầm.

**Q13 – C.** Recall = TP / (TP + FN) = 30 / 50 = 0.60. (0.75 là precision = 30 / 40.)

**Q14 – B.** Mỗi nhóm 4 bit = 1 chữ số hex: 1010 = A, 1111 = F, nên 0xAF.

**Q15 – D.** Recall = true positive rate. TPR khác nhau giữa các nhóm vi phạm equal opportunity / equalised odds: nhóm B bị bỏ sót nhiều ca bệnh hơn.

### Tự luận – đáp án mẫu

#### Question 16 – Python programs and charts (10 marks)

**Part A. Identify syntax errors (3 points)**

| Line | Error |
|---|---|
| 1 | Missing colon at the end of the function header. Correct: `def average(values):` |
| 5 | Missing closing parenthesis. Correct: `return total / len(values)` |
| 6 | Missing comma between list items. Correct: `scores = [70, 85, 90]` |

*Marking: 1 mark per correct line + explanation.*

**Part B. Correct a semantic error (3 points)**

Line **5**. Corrected line: `average = total / len(steps)`

Dividing by the fixed number 2 gives 9000.0; the average must divide by the number of values (3).

**Part C. Chart display (4 points)**

- Line 1: `import matplotlib.pyplot as plt`
- Line 2: `plt.scatter(sleep, reaction)` (also accept `plt.plot(sleep, reaction, "o")`)

*Marking: 2 marks per line. The x and y arguments must be in the correct order.*

#### Question 17 – Aggregation (10 marks)

**Part A (2 points)**

1. Grouped aggregate.
2. Groups are formed by **Ward**; the aggregate is the **mean** of length of stay: A = 9/3 = **3**, B = 20/4 = **5**, C = 12/2 = **6**.

**Part B (3 points)**

Ward B contains one unusual patient who stayed 15 days (an outlier). The mean is pulled up by this single value: three of the four Ward B patients stayed only 1 or 2 days, yet the mean is 5.

The **median** is robust to outliers and better describes a typical patient: A = **3**, B = (2 + 2)/2 = **2**, C = (5 + 7)/2 = **6**.

**Part C (5 points)**

The conclusion is **not supported**. The number of patients measures how *busy* a ward is, not how *long* patients stay.

To answer a question about length of stay, plot a typical length of stay per ward. Because of the outlier, the **median** is the best choice: A = **3**, B = **2**, C = **6** days. (Means are A = 3, B = 5, C = 6; even with the mean, Ward C is the longest.)

Ward C, not Ward B, has the longest typical stay. The original chart is misleading because the aggregate (count) does not match the question, and a ward with many short stays looks largest. The sample is also very small, so results should be reported with caution.

*Marking: 1 evaluation, 1 suitable aggregate, 2 correct values, 1 explanation.*

#### Question 18 – Data cleaning and integration (10 marks)

**Part A (2 points)**

1. **Referential integrity** using a **foreign key** (member_id in bookings) that refers to the **primary key** of the member dataset.
2. Every member_id in the booking dataset must match an existing member_id in the member dataset.

**Part B (5 points)**

- **Missing height**: check whether height is needed for the attendance analysis. If not, leave it as missing (NaN); if needed, try to obtain it from the member record, otherwise impute carefully or exclude and report how many were affected.
- **Age = -4**: invalid (outside the valid range). Flag it, check the original form or the date of birth; if it cannot be corrected, set it to missing. Do not guess a value.
- **Duplicate booking**: confirm it is the same real-world booking (same member, class, date, time), then keep one record so attendance is not double-counted.
- **Postcode 2000 with Bondi**: check against the postcode reference table (2000 = Sydney). Flag the inconsistency and correct it only when the correct suburb or postcode can be established (e.g. from the member's address).
- **kg vs lb**: use the metadata to find which source uses which unit, convert to one unit (1 lb ≈ 0.4536 kg, so 154 lb ≈ 69.9 kg) and store in one column with a clear name such as weight_kg.

*Marking: 1 mark per issue.*

**Part C (3 points)**

1. **Critic**.
2. Example: removing duplicate bookings (or dropping bookings for member M777 that do not match a member).
3. If duplicates were kept, the same attendance would be counted twice, inflating the attendance rate; removing them lowers it. Similarly, dropping unmatched bookings changes the denominator and the numerator, so the rate can rise or fall depending on whether those bookings were attended.

#### Question 19 – Privacy, fairness and GenAI (10 marks)

**Part A (2 points)**

1. **Pseudonymisation** (identifiers replaced with codes; reversible with a key).
2. If the key is leaked or stolen, every patient can be identified. Also, date of birth + postcode + gender can still re-identify patients even without the key (quasi-identifiers).

**Part B (4 points)**

1. Examples (1 mark each): replace exact date of birth with an **age band** (e.g. 40 to 49); replace postcode with a wider **region**; **aggregate** rare diagnoses; remove fields not needed for the research question; add calibrated noise to published statistics (differential privacy).
2. Example: age bands protect patients because many people share the same band, but researchers lose fine detail, e.g. they can no longer study effects that change year by year of age. The more general the field, the stronger the privacy but the less precise the analysis.

**Part C (4 points)**

1. Reflect: the claim is wrong. Pseudonymised data is not anonymous because the key still exists, and date of birth, postcode and gender together can uniquely identify many people. A diagnosis is sensitive, so re-identification would cause serious harm. A confident GenAI statement is not evidence; it must be checked against privacy principles.
2. Decide: the hospital must decide whether, and in what form, to release the data (e.g. generalise fields, restrict access through an agreement, keep the key securely separate). The hospital, not the GenAI tool, remains accountable for protecting patient privacy and complying with privacy law and ethics approval.

#### Question 20 – [DATA1002] Machine learning (15 marks)

**Part A (3 points)**

1. A → μ₁ (0). B: to μ₁ √2 ≈ 1.41, to μ₂ √61 ≈ 7.81 → μ₁. C: to μ₁ √34 ≈ 5.83, to μ₂ √5 ≈ 2.24 → μ₂. D → μ₂ (0). E: to μ₁ √2 ≈ 1.41, to μ₂ √41 ≈ 6.40 → μ₁. Clusters: **{A, B, E}** and **{C, D}**.
2. μ₁ = ((1 + 2 + 2)/3, (2 + 1 + 3)/3) = **(1.67, 2)**; μ₂ = ((6 + 7)/2, (5 + 7)/2) = **(6.5, 6)**.

**Part B (3 points)**

1. Cost has a much larger range, so it dominates the distance and age has almost no influence.
2. (56.5 − 18) / (95 − 18) = 38.5 / 77 = **0.5**.
3. Fitting on all data lets information from the test set leak into training, so the test result would be over-optimistic.

**Part C (9 points)**

1. Recall = 45 / (45 + 15) = **0.75**; Precision = 45 / (45 + 90) ≈ **0.33**; Accuracy = (45 + 850) / 1000 = **0.895**.
2. **Recall**. A false negative means a high-risk patient receives no follow-up and may be readmitted (costly, harmful). A false positive only costs an extra phone call. So catching as many true readmissions as possible matters most.
3. GenAI may state rules confidently without justification. Accuracy hides poor performance on the minority class: only 60 of 1,000 patients are readmitted, so "never readmitted" already scores 94%. To compare models: use the same train/validation split or k-fold cross-validation, compute recall, precision, F1 and the confusion matrix for each model on the validation data, choose based on the metric that matches the goal (recall here), and then report the final result once on an untouched test set.

#### Question 21 – [DATA1002] Natural language processing (15 marks)

**Part A (4.5 points)**

1. **Tokenisation**.
2. Stemming chops suffixes so that related forms map to a common stem: waiting, waits → **wait**. This reduces the vocabulary so different forms count as one feature.
3. Lemmatisation returns the dictionary form: were → **be**. It uses vocabulary and part of speech, so it produces real words and keeps meaning (e.g. better → good), whereas stemming can produce non-words (studies → studi) or merge words with different meanings.

**Part B (3 points)**

1. **TF-IDF** (term frequency × inverse document frequency).
2. IDF is based on how many documents contain a word. A word in almost every comment has a very low IDF (close to log(1) = 0), so its TF-IDF weight is small even if it appears often; it does not help distinguish comments. Rare words such as *rude* get a high IDF.

**Part C (7.5 points)**

1. Example prompt: "We classify hospital patient comments as Positive or Negative. You claimed word order never matters, so Bag of Words loses nothing. (a) Compare Bag of Words with n-grams (e.g. bigrams) or TF-IDF with bigrams. (b) Give example comments where order or negation changes meaning, e.g. 'not caring at all' vs 'caring, not rude', and 'the doctor helped the nurse' vs 'the nurse helped the doctor'. (c) Explain the risks of misclassifying negative comments. (d) Recommend an experiment on a labelled validation set (which representations and which metrics) before we choose."
2. Problem: BoW ignores order, so "not caring" and "caring" share the word *caring*, and negative comments may be classified as positive. Action: compare BoW with a bigram representation on labelled validation data, check recall/precision for the Negative class and review misclassified comments.

---

## Đề 3 – Giao thông & thời tiết

### Trắc nghiệm (giải thích)

**Q1 – C.** Data science kết hợp dữ liệu, tính toán và diễn giải để trả lời câu hỏi; vẫn cần phán đoán của con người.

**Q2 – D.** Dùng một biến đo được thay cho biến mong muốn nhưng không có là proxy data.

**Q3 – C.** n: 3, 6, 9, 12. Khi n = 9 vẫn < 10 nên cộng tiếp thành 12, rồi vòng lặp dừng.

**Q4 – B.** Sau sort: [1, 4, 7, 9]. nums[-1] - nums[0] = 9 - 1 = 8.

**Q5 – A.** f(2) dùng mặc định b = 3 → 6; f(2, 5) → 10; tổng 16.

**Q6 – D.** copy() là shallow copy: list bên trong vẫn dùng chung, nên append vào b[1] cũng thấy ở a.

**Q7 – A.** Một giá trị (max) trên toàn bộ dữ liệu, không lọc, không nhóm: simple aggregation.

**Q8 – B.** Dữ liệu đã lỗi thời so với thời điểm sử dụng: Timeliness.

**Q9 – C.** Long format có một dòng cho mỗi cặp (station, day): 4 × 7 = 28.

**Q10 – B.** Phân phối của một biến số liên tục dùng histogram.

**Q11 – D.** Với dữ liệu định lượng, vị trí trên cùng một thang đo là kênh chính xác nhất (tốt hơn length, angle/area, colour).

**Q12 – A.** Train rất cao, test thấp hơn nhiều là overfitting. Với k = 1 mỗi điểm là hàng xóm của chính nó nên train luôn 100%.

**Q13 – B.** Version control (Git) ghi lại thay đổi, cho phép rollback và hỗ trợ cộng tác. (Nó không thay thế backup.)

**Q14 – C.** 3 bản sao, 2 loại phương tiện lưu trữ khác nhau, 1 bản đặt ngoài cơ sở (off-site).

**Q15 – D.** Bỏ thuộc tính nhạy cảm chưa đủ: biến proxy (postcode) có thể vẫn mã hóa thông tin đó.

### Tự luận – đáp án mẫu

#### Question 16 – Python programs and charts (10 marks)

**Part A. Identify syntax errors (3 points)**

| Line | Error |
|---|---|
| 1 | Missing colon between the key and value in the dictionary. Correct: `"Redfern": 80` |
| 5 | Missing colon at the end of the `if` statement. Correct: `if count > highest:` |
| 8 | The string is not closed (missing closing quote). Correct: `print("Busiest station: " + busiest)` |

*Marking: 1 mark per correct line + explanation.*

**Part B. Correct a semantic error (3 points)**

Line **2**. Corrected line: `fastest = times[0]` (also accept `fastest = float("inf")` or a value larger than every time).

Starting at 0 means no travel time is ever smaller than `fastest`, so the program prints 0.

**Part C. Chart display (4 points)**

- Line 1: `import matplotlib.pyplot as plt`
- Line 2: `plt.hist(durations, bins=5)`

*Marking: 2 marks per line. A bar chart (`plt.bar`) of the raw values is not a histogram.*

#### Question 17 – Aggregation (10 marks)

**Part A (2 points)**

1. Filtered aggregate.
2. Condition: Route == 370; aggregate: **sum** of Delay → 10 + 14 = **24** minutes.

**Part B (3 points)**

1. `df.groupby("route")["delay"].mean()`
2. 301: 15/3 = **5**; 370: 24/2 = **12**; 412: 18/6 = **3**.

**Part C (5 points)**

The conclusion is **not supported**. Total delay depends on how many trips each route has: route 412 has 6 trips, route 301 only 3.

Reliability per trip should be measured with the **average delay per trip**: 301 = **5**, 370 = **12**, 412 = **3** minutes.

Route **412** is actually the most reliable (lowest average delay), and 301 is second. The total-delay chart is misleading because it mixes "how often a route runs" with "how late each trip is"; a busy route looks worse simply because it has more trips. The sample is also small, so the result should be reported with caution.

*Marking: 1 evaluation, 1 correct aggregate (mean), 2 correct values, 1 explanation.*

#### Question 18 – Data cleaning and integration (10 marks)

**Part A (2 points)**

1. Data format integration (different units and representations for the same attributes).
2. Convert to one common unit and schema: °C = (°F − 32) × 5/9, stored as temp_c; convert all dates to one format such as ISO YYYY-MM-DD, after checking the metadata to confirm 05/01/2026 means 5 January (DD/MM), not 1 May.

**Part B (5 points)**

1. Match S2 across the sources (same station, same date after date conversion). Convert 77.0 °F = (77 − 32) × 5/9 = **25.0 °C** and use it to fill the missing value.
2. -45 °C is outside the valid range (-10 to 50 °C). **Flag** it and check the original source or metadata (it could be a sign error or a sensor fault). Do not simply change it to -10 or 45.
3. Check that both rows describe the same reading. If they are exact duplicates, keep **one** record.
4. Check the station against the authoritative reference table. Flag the inconsistent location and correct it to Bankstown only when it is confirmed that the station ID is correct.
5. Run the data quality checks again: range checks, duplicate checks, consistent units/date formats and integrity constraints (station IDs exist in the reference table).

**Part C (3 points)**

1. Example prompt:
   - Review these two weather datasets before integration.
   - Convert temp_f to Celsius and convert all dates to YYYY-MM-DD (Source B uses DD/MM/YYYY); map both to one schema (station_id, location, date, temp_c).
   - Valid temperatures are -10 to 50 °C.
   - Check each station's location against the supplied station reference table.
   - Identify duplicate station/date records and missing values.
   - Recommend the required transformation or validation for each issue.
   - If the correct value cannot be established, flag the record instead of changing it automatically.
2. **Critic.** GenAI is reviewing the cleaning plan against known rules and questioning changes that cannot be justified from the available evidence.

#### Question 19 – Privacy, fairness and GenAI (10 marks)

**Part A (2 points)**

1. **Re-identification** of individual travellers.
2. The same random number links all trips of one card. Repeated exact tap-on times and stations reveal patterns such as home and work/university stations, which are often unique to one person and can be matched with other information (e.g. someone who knows where a friend lives and studies).

**Part B (4 points)**

1. Example prompt: "Act as a critical reviewer of this smart-card dataset before public release. Fields: card ID replaced by a random number, tap-on time to the second, tap-on and tap-off station, card type (Adult/Student/Senior). (a) Explain how a traveller could still be re-identified from trip patterns. (b) Identify fairness issues, e.g. whether Senior or concession users, or students who travel at unusual times, are under-represented or easier to identify. (c) Suggest concrete revisions, such as rounding times to the hour, aggregating trips to station-hour counts, removing the persistent random ID, or suppressing small counts, and explain the effect of each on the travel study."
2. **Critic**: GenAI is asked to evaluate and challenge the release plan.

**Part C (4 points)**

1. Reflect: GenAI's "no concerns" is not evidence. Location traces are among the easiest data to re-identify; a persistent random ID with exact times still exposes where a person lives and studies, which could put people at risk (e.g. stalking). Small groups such as Senior card holders at a quiet station may be identifiable from very few records.
2. Decide: I must decide whether to publish, publish an aggregated or coarsened version, or share only under a data-access agreement. The responsibility for protecting travellers' privacy and for any harm remains with me/the research group, not GenAI.

#### Question 20 – [DATA1002] Machine learning (15 marks)

**Part A (3 points)**

1. **3 clusters**: {P, Q}, {R, S}, {T}.
2. **2 clusters**: {P, Q}, {R, S, T}.
3. **P and Q**, because they merge at the lowest height (0.4), i.e. the smallest distance.

**Part B (3 points)**

1. **k = 1 overfits** (perfect training accuracy, much lower validation accuracy). **k = 101 underfits** (poor on both training and validation; the boundary is too smooth).
2. Choose **k = 15**, the highest validation accuracy with a small train/validation gap. Report its final performance once on an untouched **test set**.

**Part C (9 points)**

1. **Regression**: the target (minutes late) is a number, not a category.
2. RMSE is the typical size of the prediction error, in the target's units: predictions are off by about 4.2 minutes on average (root mean squared). **Lower is better.**
3. Both add a penalty on large weights to the loss (loss + λ × penalty) to reduce overfitting. **L1** penalises Σ|w| and pushes some weights to exactly 0, so it performs **feature selection** and shows which features matter. **L2** penalises Σw² and shrinks all weights smoothly without removing any. λ is tuned with cross-validation.
4. Training R² only shows how well the model fits data it has already seen; an overfitting model can have very high training R². GenAI's confidence is not evidence. Test it by evaluating on held-out data (validation/test set or k-fold cross-validation), ideally on a later time period (e.g. train on earlier months, test on the most recent month), and compare RMSE/R² with the training values.

#### Question 21 – [DATA1002] Natural language processing (15 marks)

**Part A (4.5 points)**

1. **Tokenisation**.
2. Stemming removes suffixes so related forms share a stem: delayed, delays → **delay**, so they are counted as the same feature.
3. The emphasis shown by capital letters ("AGAIN") and "!!!" is lost. This emphasis signals strong frustration, which could help identify complaints.

**Part B (3 points)**

1. **Natural Language Understanding (NLU)**.
2. **Natural Language Generation (NLG)**.

**Part C (7.5 points)**

1. Example prompt: "We classify commuter messages as Complaint or Not complaint. You said lemmatisation is always better than stemming. (a) Compare lemmatisation with stemming (and with no normalisation) for this task. (b) Show example messages with slang, misspellings or transport terms (e.g. 'delayed', 'cancelled', 'trackwork', 'cancelld') where the two methods give different results. (c) Explain the risks and costs, such as needing part-of-speech information, slower processing, or failing on informal text. (d) Recommend an experiment on a labelled validation set (metrics such as recall for complaints) before we choose."
2. Problem: "always better" is an over-generalised claim; lemmatisation is slower, needs a dictionary/part of speech and may handle informal social-media text poorly, and for classification it may give no improvement over stemming. Action: compare stemming, lemmatisation and no normalisation on the same labelled validation set, checking precision/recall for the Complaint class, before applying one to all messages.

---

## Đề 4 – Giáo dục đại học

### Trắc nghiệm (giải thích)

**Q1 – B.** Giai đoạn tùy chọn cuối vòng đời: automated response, triển khai predictor tự hành động trên trường hợp mới.

**Q2 – C.** Metadata là data about data: ý nghĩa cột, đơn vị, kiểu, cách thu thập, license.

**Q3 – A.** List comprehension giữ tên (n) của các cặp có m >= 65: Ann (78) và Cat (91).

**Q4 – D.** upper() → 'DATA1002'; [::2] lấy index 0, 2, 4, 6 → D, T, 1, 0.

**Q5 – B.** x trong hàm là biến local (tham số); int là immutable nên x toàn cục vẫn là 10. Hàm trả về 15.

**Q6 – C.** int("12a") gây ValueError nên bỏ qua print("A"), chạy except → B; finally luôn chạy → C.

**Q7 – B.** Lọc pandas dùng & với ngoặc quanh mỗi điều kiện; 'and' lỗi trên Series. Phương án D bỏ mất 18 và 25.

**Q8 – A.** Xóa dòng đơn giản nhưng mất dữ liệu và có thể làm lệch mẫu nếu việc thiếu không ngẫu nhiên.

**Q9 – C.** Thứ hạng có thứ tự nhưng khoảng cách giữa hạng 1 và 2 không nhất thiết bằng giữa 2 và 3: Ordinal.

**Q10 – D.** Giao tiếp trung thực phải nêu rõ giới hạn và độ bất định; che giấu giới hạn là sai.

**Q11 – A.** So sánh giá trị giữa các nhóm rời rạc dùng bar chart (trục y bắt đầu từ 0).

**Q12 – B.** False positive tốn kém → ưu tiên precision (trong số bị gắn cờ, bao nhiêu là đúng).

**Q13 – C.** 0.1 + 0.2 = 0.30000000000000004 vì số thực nhị phân không biểu diễn chính xác 0.1. Dùng math.isclose.

**Q14 – D.** Quyền theo vai trò (Manager / Analyst / Intern) là role-based access control, theo nguyên tắc least privilege.

**Q15 – D.** Informed consent: nói rõ thu thập gì, dùng thế nào và cho phép từ chối. T&C không ai đọc không phải consent thực sự.

### Tự luận – đáp án mẫu

#### Question 16 – Python programs and charts (10 marks)

**Part A. Identify syntax errors (3 points)**

| Line | Error |
|---|---|
| 4 | `=>` is not a valid operator. Correct: `if mark >= 50:` |
| 6 | Missing colon after `else`. Correct: `else:` |
| 8 | Missing closing parenthesis. Correct: `print("Passed:", passed)` |

*Marking: 1 mark per correct line + explanation.*

**Part B. Correct a semantic error (3 points)**

Line **6**. Corrected line: `percent = passed / len(marks) * 100`

Multiplying by 10 gives 7.5 instead of a percentage.

**Part C. Chart display (4 points)**

- Line 1: `import matplotlib.pyplot as plt`
- Line 2: `plt.plot(weeks, averages, marker="o")` (also accept `plt.plot(weeks, averages, "o-")`)

*Marking: 2 marks per line; 1 mark for Line 2 if the markers are missing.*

#### Question 17 – Aggregation (10 marks)

**Part A (2 points)**

1. A **filtered and grouped** aggregate.
2. Condition: Mark >= 65; group by **Tutorial**; aggregate: **count**. Results: T1 = **3**, T2 = **1** (90), T3 = **1** (67).

**Part B (3 points)**

A single average hides the **spread** of the marks. T2 has one student with 40 (fail) and one with 90 (excellent), while T1 marks are close together (65 to 75). The groups are very different even though the means are similar.

Add a measure of spread, e.g. **min and max** (T1: 65–75, T2: 40–90) or the standard deviation, or show a **box plot / dot plot** of marks per tutorial. Also note T2 has only 2 students, so its average is unreliable.

**Part C (5 points)**

The conclusion is **not supported**. `df["mark"].mean()` is a **simple aggregate** over all 9 students; it gives one overall value and cannot say anything about each tutorial.

Correct code: `df.groupby("tutorial")["mark"].mean()`

Results: T1 = 210/3 = **70**, T2 = 130/2 = **65**, T3 = 240/4 = **60**.

The tutorials differ by 10 marks, so the overall average hides real differences between groups (and T3, the largest tutorial, pulls the overall mean down). A grouped aggregate is needed to compare tutorials.

*Marking: 1 evaluation, 1 correct code, 2 correct values, 1 explanation.*

#### Question 18 – Data cleaning and integration (10 marks)

**Part A (2 points)**

1. **Referential integrity**: unit_code in the enrolment table is a **foreign key** referring to the **primary key** of the units table.
2. Every unit_code in the enrolment table must match an existing unit_code in the units table.

**Part B (5 points)**

- **Missing WAM**: find out why (e.g. first-semester student with no results yet). Exclude it from the average and report how many were excluded; do not fill it with 0. Impute only with a clear justification.
- **WAM = 112**: outside the valid range 0 to 100. Flag it and check the official results system; if it cannot be corrected, set it to missing.
- **Duplicate enrolment**: confirm it is the same student, unit and semester, then keep one record so the student is not counted twice.
- **B123 with Bachelor of Arts**: check against the degree reference table (B123 = Bachelor of Science). Flag it and correct it only after confirming whether the code or the name is wrong (e.g. from the student's enrolment record).
- **Semester formats**: standardise to one format (e.g. "S1") with a mapping such as `{"semester 1": "S1", "Sem1": "S1"}`, so grouping by semester works.

*Marking: 1 mark per issue.*

**Part C (3 points)**

1. **Critic**.
2. Example: how the missing WAM values are handled (excluding them vs replacing them with 0 or with the mean), or how the B123 record is assigned to a degree.
3. Replacing missing WAM with 0 would sharply lower the average for that degree; replacing it with the mean keeps the average but hides uncertainty; excluding it changes which students the average represents. If the B123 student is assigned to Arts instead of Science, that student's WAM moves to the wrong degree's average.

#### Question 19 – Privacy, fairness and GenAI (10 marks)

**Part A (2 points)**

1. Other features can act as **proxy variables** that are correlated with the removed attribute (or with other sensitive attributes), and historical patterns in the labels remain in the data.
2. Example: high school attended (e.g. single-sex schools) can encode gender; postcode can encode socio-economic status or ethnicity.

**Part B (4 points)**

1. **Equal opportunity / equalised odds**: true positive rates (recall) should be similar across groups. Here the model misses 45% of at-risk international students but only 15% of domestic students, so many international students who need support do not receive it.
2. Any two (1 mark each): collect more or re-weight training data for international students; check and remove proxy features; set group-aware thresholds or add fairness constraints during training; have staff review borderline cases; monitor recall per group after deployment.

**Part C (4 points)**

1. Reflect: overall accuracy says nothing about fairness. It can be high while one group is treated much worse (recall 0.55 vs 0.85), and it can be inflated if most students are not at risk (imbalanced classes). Fairness needs per-group error rates. A confident GenAI statement is not evidence.
2. Decide: I must decide whether the model can be deployed now, needs to be fixed first, or should only be used with human review. The university and I remain responsible for the impact on students; GenAI cannot take that responsibility.

#### Question 20 – [DATA1002] Machine learning (15 marks)

**Part A (3 points)**

1. **Supervised classification** (labelled, category output).
2. **Unsupervised clustering** (no labels).
3. **Supervised regression** (numeric output).

**Part B (3 points)**

1. The average of the neighbours: (70 + 64 + 76) / 3 = **70**.
2. Logins have a much larger range, so they would dominate the Euclidean distance and hours studied would have almost no effect. Scaling (min-max or z-score) puts both features on a comparable scale.

**Part C (9 points)**

1. **Random forest**: (a) it has the highest test accuracy (86%), and performance on new students is the goal; (b) the single unlimited tree is clearly overfitting (100% vs 72%), while the forest averages many trees built on different samples/features, which reduces variance. Logistic regression generalises but underfits slightly (lower on both sets).
2. Split the data into k folds; train each model on k − 1 folds and evaluate on the remaining fold; rotate so every fold is used once for testing; average the k scores. Every record is used for testing once, so the comparison depends less on one lucky split.
3. It is an over-general claim; GenAI can state things confidently without evidence. Random forests can still overfit, e.g. with very deep trees on small or noisy data. Test it: train forests with different settings (tree depth, number of trees) and compare training vs validation accuracy (or cross-validated scores); a large gap shows overfitting.

#### Question 21 – [DATA1002] Natural language processing (15 marks)

**Part A (4.5 points)**

1. S1 = **[1, 1, 1, 0]**; S2 = **[1, 1, 1, 1]**.
2. BoW only counts words and ignores order. The vectors share three of four words and differ only by "not", whose link to "clear" is lost, so the opposite sentiment is weakly represented.
3. **n-grams** (e.g. bigrams): S2 contains the feature "not clear", which S1 does not, so the negation is captured as one unit. (Word embeddings that consider context are also acceptable.)

**Part B (3 points)**

1. IDF measures how **rare** a word is across all documents (comments): words appearing in fewer documents get a higher IDF.
2. IDF = log(500 / 500) = log(1) = **0**, so the TF-IDF weight of *unit* is 0. A word that appears everywhere does not help distinguish comments.

**Part C (7.5 points)**

1. Example prompt: "We classify student unit feedback using TF-IDF features. You claimed TF-IDF understands meaning so 'excellent' and 'outstanding' are treated as similar. (a) Compare TF-IDF with a representation that captures meaning, such as word embeddings. (b) Show example comments with synonyms or paraphrases ('excellent tutor' vs 'outstanding tutor', 'not helpful' vs 'unhelpful') and explain how TF-IDF represents them. (c) Explain the risks for classification if synonyms are treated as unrelated features. (d) Recommend an experiment on a labelled validation set comparing the options, with the metrics to use."
2. Problem: the claim is false. TF-IDF treats every distinct word as a separate feature, so 'excellent' and 'outstanding' share nothing; the model may fail on comments that use words not seen in training. Action: test the claim directly (compare the TF-IDF vectors / similarity of such comments) and compare TF-IDF with an embedding-based representation on labelled validation data before choosing.

---

## Đề 5 – Ngân hàng & thương mại điện tử

### Trắc nghiệm (giải thích)

**Q1 – B.** Vòng đời là vòng lặp: một quyết định thường đặt ra câu hỏi mới (can thiệp có hiệu quả không?).

**Q2 – D.** Dữ liệu tự thu thập trực tiếp (khảo sát do mình thực hiện) là primary source.

**Q3 – B.** 100 + 20 = 120; 120 - 150 < 0 nên continue (bỏ qua); 120 + 30 = 150.

**Q4 – C.** Thêm key 'kiwi' → 3 phần tử; giá 'apple' tăng từ 2 lên 3.

**Q5 – C.** Hàm không có return nên trả về None (biến s chỉ tồn tại bên trong hàm).

**Q6 – A.** sorted → [1, 3, 4, 8, 9]; [1:3] lấy index 1 và 2 → [3, 4].

**Q7 – C.** Grouped aggregation: groupby theo cột nhóm (region), chọn cột giá trị (sales), rồi sum.

**Q8 – A.** Các bản ghi mâu thuẫn nhau về cùng một thực thể: Consistency.

**Q9 – D.** Normalisation: tách thông tin thực thể lặp lại sang bảng riêng theo khóa, tiết kiệm chỗ và tránh bản sao mâu thuẫn.

**Q10 – B.** Trục y bị cắt (truncated) làm khác biệt nhỏ trông rất lớn.

**Q11 – A.** Khoảng 1/12 nam giới mù màu, in đen trắng mất màu; nên mã hóa thêm bằng nhãn, hình dạng, hoa văn.

**Q12 – B.** Đúng 99% (toàn bộ giao dịch không gian lận) nhưng không bắt được ca gian lận nào → recall = 0. Accuracy gây hiểu lầm với dữ liệu mất cân bằng.

**Q13 – C.** 200 = 128 + 64 + 8 → 1100 1000.

**Q14 – A.** Rủi ro lưu trữ cloud: phụ thuộc nhà cung cấp và data jurisdiction (luật của nước đặt máy chủ).

**Q15 – D.** Differential privacy thêm nhiễu có kiểm soát vào kết quả truy vấn: bảo vệ chứng minh được, đổi lại kết quả kém chính xác hơn.

### Tự luận – đáp án mẫu

#### Question 16 – Python programs and charts (10 marks)

**Part A. Identify syntax errors (3 points)**

| Line | Error |
|---|---|
| 3 | Missing colon at the end of the `for` statement. Correct: `for t in transactions:` |
| 5 | Indentation error: the body of the `if` must be indented further. Correct: `        deposits = deposits + t` |
| 7 | Missing comma between the arguments. Correct: `print("Count:", len(transactions))` |

*Marking: 1 mark per correct line + explanation.*

**Part B. Correct a semantic error (3 points)**

Line **5**. Corrected line: `withdrawn = withdrawn - t` (also accept `withdrawn = withdrawn + abs(t)`)

Adding the negative values gives -50 instead of 50.

**Part C. Chart display (4 points)**

- Line 1: `plt.bar(months, orders)`
- Line 2: `plt.ylabel("Orders")`

*Marking: 2 marks per line. `plt.xlabel` for Line 2 is incorrect because the horizontal axis is already labelled.*

#### Question 17 – Aggregation (10 marks)

**Part A (2 points)**

1. Grouped aggregate.
2. Groups are formed by **Category**; the aggregate is **sum** of order value: Books = **90**, Electronics = **1000**, Toys = **140**.

**Part B (3 points)**

A **filtered and grouped aggregate**: keep only orders with value > 35, then sum per Category.

The filter must be applied first because the question is only about large orders; summing all orders would include small orders and overstate the figure.

Books = **40**; Electronics = 400 + 600 = **1000**; Toys = 45 + 50 = **95**.

**Part C (5 points)**

The conclusion is **not supported**. The number of orders shows how *often* customers buy, not how much *money* each category brings in.

For revenue, plot the **total (sum) of order value per category**: Books = **90**, Electronics = **1000**, Toys = **140**.

Electronics generates far more revenue (about 82% of the total) even though it has the fewest orders. The original chart is misleading because the aggregate (count) does not match the question; many small orders make Toys look important. The sample is also very small, and profit (not just revenue) may matter for "importance".

*Marking: 1 evaluation, 1 correct aggregate (sum), 2 correct values, 1 explanation.*

#### Question 18 – Data cleaning and integration (10 marks)

**Part A (2 points)**

1. Data format integration (different units for the same attribute).
2. Convert to one common unit and schema, e.g. divide amount_cents by 100 and store it as amount_aud; also map branch to branch_id.

**Part B (5 points)**

1. Match X2 across the sources. After confirming it is the same transaction, convert 8999 cents = **89.99 AUD** and use it to fill the missing value.
2. 25,000 AUD is above the valid maximum (10,000 AUD). **Flag** it and check the original system (it may be a data-entry error or a special transaction type). Do not simply change it to 10,000 or delete it.
3. Check that both rows are the same real-world transaction. If they are exact duplicates, keep **one** record (otherwise totals are double-counted).
4. Check against the authoritative branch table (B30 = Brisbane). Flag the inconsistent city and correct it only when it is confirmed that the branch ID is correct.
5. Run the data quality checks again: range checks, duplicate checks and integrity constraints (unique txn_id, valid branch IDs and cities).

**Part C (3 points)**

1. Example prompt:
   - Review these two bank transaction datasets before integration.
   - Convert amount_cents to AUD (divide by 100) and map both sources to one schema (txn_id, branch_id, city, amount_aud).
   - Valid amounts are 0.01 to 10,000 AUD.
   - Check each branch and city pair against the supplied branch reference table.
   - Identify duplicate transaction IDs and missing values.
   - Recommend the required transformation or validation for each issue.
   - If the correct value cannot be established, flag the record instead of changing it automatically.
2. **Critic.** GenAI is reviewing the cleaning plan against known rules, identifying risks and questioning changes that cannot be justified from the evidence.

#### Question 19 – Privacy, fairness and GenAI (10 marks)

**Part A (2 points)**

1. **Re-identification**: date of birth + postcode + gender (plus exact income) are quasi-identifiers that together can single out one customer, and the bank holds other records that could be matched to them.
2. Examples: ask for an **age band** instead of the exact date of birth; ask for an **income band** instead of exact dollars; use a wider region instead of postcode; remove fields not needed for the analysis.

**Part B (4 points)**

1. Example prompt: "Act as a critical reviewer of this bank customer wellbeing survey. Fields: customer number (to be removed), exact date of birth, postcode, gender (M/F only), exact annual income, stress about money (1 to 5). (a) Identify fields that, alone or combined, could still re-identify a customer. (b) Identify fairness problems, e.g. gender options that exclude some customers, or questions that low-income customers may feel uncomfortable answering, which could bias who responds. (c) Suggest specific revisions for each field (bands, wider areas, inclusive options, 'prefer not to say') and say whether each field is necessary for the wellbeing question."
2. **Critic**: GenAI is asked to challenge and evaluate the draft.

**Part C (4 points)**

1. Reflect: "no concerns" is not evidence. Exact income combined with date of birth and postcode is highly identifying, and the bank already holds customers' financial records, so linking is easy. Financial stress is sensitive; a breach could cause real harm. M/F only may also exclude some customers. GenAI can miss this context.
2. Decide: I must decide whether to release the survey as drafted or revise it (bands, inclusive options, remove unnecessary fields, restricted access to responses). I and the bank stay responsible for protecting customers and for the consequences; GenAI cannot be held accountable.

#### Question 20 – [DATA1002] Machine learning (15 marks)

**Part A (3 points)**

1. k-means is **sensitive to the initial centroids**: it only converges to a **local** optimum, so different starting points can end in different clusterings.
2. Run k-means several times with different random initial centroids and keep the best result (e.g. the lowest within-cluster distance or the highest silhouette score); also check that the features are scaled.

**Part B (3 points)**

1. Euclidean = √((5 − 2)² + (7 − 3)²) = √(9 + 16) = **5**. Manhattan = |5 − 2| + |7 − 3| = **7**.
2. **Scale** the features (min-max or standardisation, fitted on training data), otherwise the amount dominates the distance.

**Part C (9 points)**

1. Accuracy = (40 + 9,790) / 10,000 = **0.983**; Precision = 40 / (40 + 160) = **0.20**; Recall = 40 / (40 + 10) = **0.80**.
2. Only 50 of 10,000 transactions (0.5%) are fraud, so predicting "not fraud" for everything would already score 99.5% accuracy while catching no fraud. Accuracy hides performance on the rare class. If a missed fraud (FN) is very costly, prioritise **recall**, while keeping precision acceptable (F1 or the confusion matrix).
3. The suggestion is wrong: recall would be 100% but precision would be 50 / 10,000 = 0.5%, so every customer's payment would be blocked; the model is useless. GenAI's confident claim is not evidence. Choose the threshold on a validation set: try several thresholds, compute precision and recall (and the cost of FP vs FN) for each, pick the one that meets the bank's goal, then confirm once on the test set.

#### Question 21 – [DATA1002] Natural language processing (15 marks)

**Part A (4.5 points)**

1. **not**: removing it turns "not happy" into "happy", reversing the sentiment of a clearly negative email.
2. Stemming chops suffixes so related forms map to a common stem: refunded, refunding, refunds → **refund**.
3. Lemmatisation gives the dictionary form: am → **be**. It uses vocabulary and part of speech, so it returns real words with the correct meaning, while stemming can create non-words or merge words with different meanings.

**Part B (3 points)**

1. **Classification** (supervised): the categories are known in advance and the model learns from labelled examples.
2. The labels are inconsistent, so the training data contains noise (garbage in, garbage out). The model learns from unreliable labels and its measured accuracy is also unreliable. The bank should clarify the labelling guidelines and re-check agreement before training.

**Part C (7.5 points)**

1. Example prompt: "We plan a chatbot that answers customer questions about our bank fees. The manager claims GenAI replies will always be accurate. (a) Compare free-text generation with an approach that retrieves answers from our official fee schedule and quotes it. (b) Give example questions where a generated answer could be wrong or invented, e.g. fees for international transfers, recently changed fees, or account types not in the schedule. (c) Explain the risks: hallucinated fees, outdated information, misleading customers, complaints and legal issues. (d) Recommend tests before launch: a set of real customer questions with known correct answers, accuracy checks against the fee schedule, and review by staff."
2. Problem: GenAI can **hallucinate**, producing confident but false fee information, and may not know the bank's current fees. Action: test the chatbot on a set of questions with verified answers from the official fee schedule, require it to answer from (and cite) the schedule, and have staff review results before launch.
