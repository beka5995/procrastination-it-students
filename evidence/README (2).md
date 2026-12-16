# Survey evidence and results for all 17 questions

[Google Forms summary](forms_summary.png) · [Excel export](Context%20Switching%20-%20Survey%20Results.xlsx) · [Grouped data](../analysis/data/counts.json) · [Research paper](../publication/Survey_Paper.pdf)

**523 submissions** were recorded from 6 November through 15 December 2026. Every submission contains answers to all 17 numbered questions. That gives **8,891 recorded answers**, including **7,322 ratings** on a 1–5 scale.

[Source check](#source-check) · [Student background](#student-background) · [Digital distractions](#digital-distractions) · [Mental load](#mental-load) · [Academic delay](#academic-delay) · [Response patterns](#response-patterns) · [Verification](#verification)

## Source check

| Measure | Google Forms screenshot | Excel export |
|---|---:|---:|
| Submissions | 523 | 523 rows, excluding the header |
| Age 20–21 | 69.6% | 364 of 523 (69.6%) |
| Third year | 42.4% | 222 of 523 (42.4%) |

The screenshot shows the response count and the first two charts. The tables below use the workbook for all 17 questions. The screenshot does not show every question.

<details>
<summary>View the Google Forms summary</summary>

![Google Forms summary showing 523 submissions, age and year of study](forms_summary.png)

</details>

### How to read the tables

Each question has **523 answers, 0 missing values and 100% completion** among submitted forms. The number of students invited is unknown, so we cannot calculate the participation rate. Each percentage uses 523 as the denominator. Rounding to one decimal place can make totals differ slightly from 100%.

Column A contains timestamps. The separate eligibility and consent item in column B is blank in all 523 rows. Neither column is part of Q1–Q17. Agreement between the sources supports the reported counts. It cannot establish who submitted each form, whether anyone submitted twice or whether consent was obtained.

## Student background

### Q1. What is your age?

| Answer | Count | Share |
|---|---:|---:|
| 18–19 | 94 | 18.0% |
| 20–21 | 364 | 69.6% |
| 22–23 | 60 | 11.5% |
| 24–25 | 3 | 0.6% |
| 26 or older | 2 | 0.4% |
| Prefer not to answer | 0 | 0.0% |
| **Total** | **523** | **100%** |

### Q2. What is your current year of study?

| Answer | Count | Share |
|---|---:|---:|
| 1st year | 46 | 8.8% |
| 2nd year | 68 | 13.0% |
| 3rd year | 222 | 42.4% |
| 4th year | 182 | 34.8% |
| 5th year or above | 0 | 0.0% |
| Postgraduate | 5 | 1.0% |
| **Total** | **523** | **100%** |

### Q3. What is your field of study?

| Answer | Count | Share |
|---|---:|---:|
| Computer Science | 120 | 22.9% |
| Cybersecurity | 126 | 24.1% |
| Digital Engineering | 105 | 20.1% |
| Digital Management and Design | 78 | 14.9% |
| Software Engineering | 94 | 18.0% |
| **Total** | **523** | **100%** |

Age and year options with zero responses appear in the Forms screenshot. Q3 lists the fields present in the spreadsheet.

For Q4–Q17 each rating column shows **count (percentage)**. The final column combines ratings 4 and 5. The same submission can contribute a high rating to several questions. The workbook contains numeric values without the original scale labels, so the tables retain numbers.

## Digital distractions

Checking notifications had the most ratings of 4 or 5 (197, 37.7%). Unrelated websites had the fewest (181, 34.6%). The Friedman test used all five levels and found no clear overall ranking (p = 0.791).

- **Q4.** How often did you check personal messages while programming?
- **Q5.** How often did you stop working to check notifications?
- **Q6.** How often did you switch to unrelated browser tabs?
- **Q7.** How often did you leave your code editor to visit unrelated websites?
- **Q8.** How often did videos or background media distract you?
- **Q9.** How often did you check social media while programming?

| Item | 1 | 2 | 3 | 4 | 5 | 4 or 5 |
|---|---:|---:|---:|---:|---:|---:|
| Q4 | 73 (14.0%) | 84 (16.1%) | 178 (34.0%) | 82 (15.7%) | 106 (20.3%) | 188 (35.9%) |
| Q5 | 74 (14.1%) | 76 (14.5%) | 176 (33.7%) | 86 (16.4%) | 111 (21.2%) | 197 (37.7%) |
| Q6 | 79 (15.1%) | 79 (15.1%) | 180 (34.4%) | 84 (16.1%) | 101 (19.3%) | 185 (35.4%) |
| Q7 | 70 (13.4%) | 80 (15.3%) | 192 (36.7%) | 87 (16.6%) | 94 (18.0%) | 181 (34.6%) |
| Q8 | 81 (15.5%) | 84 (16.1%) | 170 (32.5%) | 83 (15.9%) | 105 (20.1%) | 188 (35.9%) |
| Q9 | 78 (14.9%) | 74 (14.1%) | 184 (35.2%) | 84 (16.1%) | 103 (19.7%) | 187 (35.8%) |

## Mental load

Mental demand received 208 ratings of 4 or 5 (39.8%). Difficulty regaining focus received 170 (32.5%).

- **Q10.** The work was mentally demanding.
- **Q11.** I needed substantial mental effort.
- **Q12.** I struggled to stay focused.
- **Q13.** I found it difficult to regain focus.

| Item | 1 | 2 | 3 | 4 | 5 | 4 or 5 |
|---|---:|---:|---:|---:|---:|---:|
| Q10 | 70 (13.4%) | 70 (13.4%) | 175 (33.5%) | 109 (20.8%) | 99 (18.9%) | 208 (39.8%) |
| Q11 | 73 (14.0%) | 74 (14.1%) | 178 (34.0%) | 91 (17.4%) | 107 (20.5%) | 198 (37.9%) |
| Q12 | 82 (15.7%) | 74 (14.1%) | 180 (34.4%) | 86 (16.4%) | 101 (19.3%) | 187 (35.8%) |
| Q13 | 85 (16.3%) | 85 (16.3%) | 183 (35.0%) | 76 (14.5%) | 94 (18.0%) | 170 (32.5%) |

## Academic delay

Choosing easier tasks received 198 ratings of 4 or 5 (37.9%). Switching to unrelated digital activities to postpone work received 189 (36.1%).

- **Q14.** I delayed starting planned coursework.
- **Q15.** I avoided difficult academic tasks.
- **Q16.** I completed easier tasks instead of difficult ones.
- **Q17.** I switched to unrelated digital activities to postpone my work.

| Item | 1 | 2 | 3 | 4 | 5 | 4 or 5 |
|---|---:|---:|---:|---:|---:|---:|
| Q14 | 70 (13.4%) | 82 (15.7%) | 177 (33.8%) | 85 (16.3%) | 109 (20.8%) | 194 (37.1%) |
| Q15 | 75 (14.3%) | 86 (16.4%) | 179 (34.2%) | 91 (17.4%) | 92 (17.6%) | 183 (35.0%) |
| Q16 | 75 (14.3%) | 78 (14.9%) | 172 (32.9%) | 85 (16.3%) | 113 (21.6%) | 198 (37.9%) |
| Q17 | 68 (13.0%) | 82 (15.7%) | 184 (35.2%) | 71 (13.6%) | 118 (22.6%) | 189 (36.1%) |

## Response patterns

All 523 rows contribute to the main analysis. In 151 rows (28.9%), the same rating appeared in all 14 scored items. A constant answer can be genuine. We repeated the calculations on the 372 rows with varied ratings to see how sensitive the results were to that pattern.

| Pattern across Q4–Q17 | Submissions | Share of all 523 |
|---|---:|---:|
| All 1s | 5 | 1.0% |
| All 2s | 5 | 1.0% |
| All 3s | 105 | 20.1% |
| All 4s | 10 | 1.9% |
| All 5s | 26 | 5.0% |
| Two or more distinct ratings | 372 | 71.1% |

| Spearman correlation | All 523 | Varied ratings only, 372 |
|---|---:|---:|
| Distraction frequency and mental load | 0.287 | 0.065 |
| Mental load and academic delay | 0.212 | −0.033 |

The three scores are averages of Q4–Q9, Q10–Q13 and Q14–Q17 respectively. Both correlations moved close to zero in the second calculation. The survey cannot establish that distractions caused academic delay.

## Verification

From the repository root on Windows, install the dependencies and regenerate the [statistics](../analysis/results/grouped.txt) and [charts](../analysis/figures/) from grouped data.

```powershell
py -m pip install -r requirements.txt
py run_all.py
```

An authorized reviewer can check the original export against the grouped analysis inputs.

```powershell
py analysis/verify_export.py "evidence/Context Switching - Survey Results.xlsx"
```

The script verifies the total, the two demographic counts above and the grouped analysis inputs. To check a specific percentage in Excel, count the relevant option in rows 2–524 and divide by 523. For example, Q5 is column G. Format the following result as a percentage to obtain 37.7%.

```excel
=COUNTIF(G2:G524,">=4")/523
```

The original workbook has the following SHA-256 digest.

```text
14c3cfa517f32c0bf5edf0435d2eec8fe961df72516c815cf61c024600be5544
```

The digest identifies a particular copy of the workbook. Editing or re-saving a workbook can change the digest even when the response values stay the same.
