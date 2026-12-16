# Context Switching in IT Students

**Mashat Bekzhan and Nursultan Sultan** · Narxoz University · Research Methods

We analyzed **523 Google Forms submissions** to find out which digital activities interrupt programming and whether students who report more distractions also report greater mental effort and more academic delay.

[Research paper (PDF)](publication/Survey_Paper.pdf) · [All 17 questions and response distributions](evidence/README%20%282%29.md) · [Statistical output](analysis/results/grouped.txt)

## 1. Run the analysis

Use **Python 3.11 or 3.12**. The repository includes the grouped survey data. You can reproduce the results without Excel, a Google account or an API key.

### Windows, VS Code and PowerShell

If you have Git, open a terminal in a folder where you want to keep the project and run these commands once.

```powershell
git clone https://github.com/beka5995/procrastination-it-students.git
cd procrastination-it-students
```

If you already have the project, skip the clone. In VS Code, choose **File → Open Folder**, select the folder containing both `run_all.py` and `requirements.txt`, then choose **Terminal → New Terminal**. If you downloaded a ZIP, extract it first.

Check your Python version, install the four required packages and run the analysis.

```powershell
py --version
py -m pip install -r requirements.txt
py run_all.py
```

For later runs, use just **`py run_all.py`**. If Windows recognizes only `python`, replace `py` with `python` in all three commands.

<details>
<summary>macOS and Linux</summary>

From the repository root, create an isolated environment and run the project.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_all.py
```

</details>

### Check that the run worked

The terminal prints the item means, response counts and test results. Look for the two sections **All 523** and **Varied 372**. The last line should read

```text
Results saved in analysis/results and analysis/figures.
```

| Output | What to check |
|---|---|
| [Statistical report](analysis/results/grouped.txt) | The full-sample Friedman p-value rounds to 0.791. The two main correlations round to 0.287 and 0.212. |
| Activity chart · [PNG](analysis/figures/activities.png) · [PDF](analysis/figures/activities.pdf) | Six activities, with notifications at 37.7%. |
| Correlation chart · [PNG](analysis/figures/correlations.png) · [PDF](analysis/figures/correlations.pdf) | Two comparisons, each shown for both samples. |

The script saves the charts without opening a window. To view both in PowerShell, run

```powershell
Start-Process .\analysis\figures\activities.png
Start-Process .\analysis\figures\correlations.png
```

Each run rewrites the report and four chart files. The [original workbook analysis log](analysis/results/metrics.txt) stays unchanged for comparison.

## 2. Why study context switching?

Imagine a student debugging a Python loop. Opening documentation may help solve the problem. Opening a personal message may interrupt the same task. A window log records both switches, but it cannot tell us why the student left the editor.

We asked about specific activities and how hard students found it to focus. We measured academic delay separately because a student can work hard on a difficult task and still start on time.

| Research question | How we answered it |
|---|---|
| **RQ1.** Do the six distractions differ in how students rank them? | Compare all six ratings within each submission using the Friedman test. |
| **RQ2.** Do students who report more distractions also report greater mental load? | Calculate Spearman’s correlation between distraction frequency and mental load. |
| **RQ3.** Do students who report greater mental load also report more academic delay? | Calculate Spearman’s correlation between mental load and delay. |

We also checked whether the answers to RQ2 and RQ3 changed when we set aside submissions that used the same rating for every item. This decision had a substantial effect on the conclusions.

## 3. Survey and scoring

The [Google Forms summary](evidence/forms_summary.png) and the spreadsheet both show 523 submissions, recorded from 6 November to 15 December 2026. Of these, 364 (69.6%) reported an age of 20–21 and 222 (42.4%) reported being in their third year.

All 523 submissions contain answers to the 17 numbered questions. Q1–Q3 cover age, year of study and field. The remaining **14 items provide 7,322 ratings** on a 1–5 scale. For the full wording and percentages by option, see the [question-by-question tables](evidence/README%20%282%29.md).

| Score | Items | What the questions cover | Calculation per submission |
|---|---|---|---|
| Distraction frequency | Q4–Q9 | Messages, notifications, unrelated tabs and websites, background media and social feeds | Sum of six ratings ÷ 6 |
| Mental load (CLI) | Q10–Q13 | Mental demand, effort, staying focused and regaining focus | Sum of four ratings ÷ 4 |
| Academic delay (PI) | Q14–Q17 | Starting late, avoiding hard tasks, choosing easier work and switching activities to postpone work | Sum of four ratings ÷ 4 |

All three scores range from 1 to 5. A higher value means a higher reported level of that experience. The frequency score cannot tell us the number of interruptions per hour. One visit to a social network could fit several questions.

## 4. How the Python code works

1. [run_all.py](run_all.py) starts the analysis with the same Python interpreter used in the terminal. It prints the results and writes the report.
2. [statistics_survey.py](analysis/statistics_survey.py) reads [counts.json](analysis/data/counts.json). The file contains grouped score pairs, item summaries, rank totals and variance information for both samples.
3. The code reconstructs the ranks needed for each comparison. For example, if a score pair appears ten times, it contributes ten observations to that correlation. Dividing each score sum by its fixed item count preserves the rank order.
4. SciPy calculates rank statistics and p-values. NumPy handles score summaries, and Matplotlib saves the figures. The optional workbook check uses openpyxl. The [requirements file](requirements.txt) pins the package versions.

The grouped tables preserve the information needed for the reported comparisons. They do not reconstruct a linked record of all answers for each individual.

## 5. Results and interpretation

### RQ1. Which distractions were most common?

We counted how many submissions rated each activity 4 or 5. For example, **86** responses rated notifications 4 and **111** rated them 5. Together, 197 ÷ 523 × 100 gives **37.7%**.

| Activity | Mean rating, 1–5 | Rated 4 or 5 | Share |
|---|---:|---:|---:|
| Checking notifications | 3.161 | 197 | 37.7% |
| Personal messages | 3.122 | 188 | 35.9% |
| Background media | 3.090 | 188 | 35.9% |
| Social feeds | 3.115 | 187 | 35.8% |
| Unrelated browser tabs | 3.094 | 185 | 35.4% |
| Unrelated websites | 3.105 | 181 | 34.6% |

![Share of submissions rating each distraction 4 or 5](analysis/figures/activities.png)

The chart highlights ratings of 4 and 5. The **Friedman test** uses all five rating levels. It ranks the six activities within each submission, giving tied ratings their average rank. This keeps the six answers from the same form together.

The test gave **χ²(5) = 2.400, p = 0.791**. Kendall’s **W = 0.00092** indicates very little agreement about which activities ranked highest. Notifications led by count, but the data gave no clear evidence that one distraction consistently ranked above the others. We therefore did not run pairwise follow-up tests.

### RQ2 and RQ3. How did the scores relate to each other?

**Spearman’s ρ** ranges from −1 to +1. A positive value means that higher scores on one measure tend to accompany higher scores on the other. A value near zero indicates little consistent rank association. A correlation of 0.287 does not mean a 28.7% increase in mental load.

| Comparison | All 523, ρ | Adjusted p | Varied 372, ρ | Adjusted p |
|---|---:|---:|---:|---:|
| RQ2 · Frequency and mental load | 0.287 | < 0.001 | 0.065 | 0.420 |
| RQ3 · Mental load and delay | 0.212 | < 0.001 | −0.033 | 0.522 |

![Two weak positive correlations in the full sample move close to zero in the sensitivity check](analysis/figures/correlations.png)

We used two-sided tests and applied the **Holm correction** to the two main correlations within each sample. This reduces the chance of a false positive when testing two related questions. Both full-sample associations were weak despite their small p-values. Neither reached the 0.05 threshold in the sensitivity check.

### Why compare 523 and 372 submissions?

The main analysis keeps every complete submission. **151 submissions (28.9%)** used one rating across all 14 items, including 105 that selected 3 throughout. The second calculation keeps the 372 submissions that used at least two different values.

A row of fourteen fives places all three scores at the top of their ranges. A row of fourteen ones places them at the bottom. These patterns can move the rankings together. Removing them also narrows the range of scores and changes the sample. A constant answer can be genuine, so we report both calculations.

Q17 explicitly mentions switching activities to delay work. When we left it out of the delay score, the load–delay correlation was **0.194** for all responses and **−0.055** for varied responses. Changing which rows we included mattered more than removing this one question.

### How to read the three “Mean SD alpha” lines

The report prints these rows in the same order for each sample.

| Score | Mean, all | SD, all | α, all | Mean, varied | SD, varied | α, varied |
|---|---:|---:|---:|---:|---:|---:|
| 1. Distraction frequency | 3.114 | 0.707 | 0.531 | 3.034 | 0.589 | 0.048 |
| 2. Mental load | 3.115 | 0.790 | 0.444 | 3.036 | 0.721 | 0.064 |
| 3. Academic delay | 3.140 | 0.772 | 0.398 | 3.070 | 0.698 | −0.037 |

- **Mean** is the average of the submission scores. The full-sample means were close to the midpoint of 3.
- **SD** is the sample standard deviation. A larger value means the scores vary more across submissions.
- **Cronbach’s α** measures how consistently the questions in a group vary together. The low values for load and delay limit confidence in each as a single scale. The negative value for delay in the varied group indicates negative average covariance between its items. The frequency questions cover distinct activities, so they need not all rise together.

The scores describe patterns in this questionnaire. They should not be used to grade students or classify an individual as a procrastinator.

## 6. Verify the results against the export

The standard run uses grouped counts. An authorized reviewer with the original Excel export can also run the following command after replacing the example path.

```powershell
py analysis/verify_export.py "C:\path\to\export.xlsx"
```

The [verification script](analysis/verify_export.py) checks the submission count, the age 20–21 count and the third-year count. It reads ratings from columns F–S, rebuilds the grouped inputs in a temporary folder and compares them with the repository copy. A successful check ends with

```text
PASS: summary counts and grouped analysis inputs agree.
```

The SHA-256 digest identifies the workbook copy. A match supports data consistency. It cannot verify who submitted each response or whether anyone answered twice. The combined eligibility and consent field in column B was blank throughout. The 100% completion figure refers only to the 17 numbered questions among submitted forms. The number invited is unknown.

## 7. Conclusion and next study

Students reported similar frequencies across the six distractions. The weak positive associations between distraction, effort and delay moved close to zero when we changed one inclusion rule. **The survey does not establish that switching causes academic delay.** A difficult assignment could affect both effort and the decision to start late.

A follow-up study could confirm consent separately, test the questionnaire wording and define response checks before recruitment. Each student could then complete two comparable programming tasks, one with alerts and one without. Varying task order and recording actual start times would help separate perceived effort from observed delay.

The source code is licensed under the MIT License. The research dataset is not covered by the software license. Only de-identified survey responses may be shared, subject to participant consent and research ethics requirements.
