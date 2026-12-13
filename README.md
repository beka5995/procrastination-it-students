# Context Switching in IT Students
## A Cognitive Load Protocol and Synthetic Pilot

**Mashat Bekzhan and Nursultan Sultan** · Narxoz University · Research Methods · SCOM3001-ENG-9 · Paper P356

[Read the four-page IEEE paper](paper/IEEE_Bekzhan_Nursultan.pdf) · [Inspect the data](data/raw/test_run.jsonl) · [Check the statistics](results/exam.json) · [Review individual pairs](results/pairs.csv)

When a student leaves the code editor, they might be checking documentation or answering an unrelated message. A window change alone cannot tell us which happened. We designed a study to separate those activities and built a Python program to compare cognitive load during focused and interrupted programming.

**What we tested.** We used 90 synthetic records to check how the program matches observations, handles errors and calculates uncertainty. No students participated. The mean change in cognitive load was **+0.515 points** after filtering and **+0.485** when we kept every evaluation score. This shows how a data-cleaning decision changes the estimate. It does not establish that interruptions cause procrastination in students.

## Where to start

| To review | Open |
|---|---|
| Research design, numbered equations and questionnaire | [Final paper and protocol appendix](paper/IEEE_Bekzhan_Nursultan.pdf) |
| Installation and execution | [Run in VS Code](#run-in-vs-code) |
| Input fields and selection rules | [Data and sample sizes](#data-and-sample-sizes) |
| Meaning of each chart | [Figures](#figures) |
| Published values and checks | [Results](#results) and [Validation](#validation) |

## Research questions and scope

| Question | Design | Status |
|---|---|---|
| RQ1. Which unrelated digital activities are most frequent? | Compare six frequency ratings within each respondent using Friedman ranks and, if warranted, Holm-adjusted follow-ups. | Planned survey |
| RQ2a. Do more unrelated switches accompany greater load? | Two-sided Spearman correlation between switch count and recalled load. | Planned survey |
| RQ2b. Is mean load higher under interruptions? | Compare focused and interrupted scores for the same identifier. | Implemented on synthetic data |
| RQ3. Is greater load associated with academic delay? | Two-sided Spearman correlation between recalled load and the Procrastination Index. | Planned survey |

In the proposed human study, each student would complete two matched 20-minute Python exercises separated by five minutes of rest. The focused baseline allows relevant documentation and silences unrelated alerts. The interrupted block adds four ten-second prompts at minutes 4, 8, 12 and 16. We would vary task and condition order across students. The contrast includes time spent responding to prompts.

The archived data predate this proposed schedule. Their switch counts do not establish whether a prompt was answered or whether a lookup was relevant. The appendix describes what we would record in a future study.

## Run in VS Code

### 1. Open the project root

Download the repository through **Code → Download ZIP** and extract it. Alternatively, if Git is installed, run the following command in a terminal.

```bash
git clone https://github.com/beka5995/procrastination-it-students.git
```

In VS Code choose **File → Open Folder**. Select the folder containing **both** `run_all.py` and `requirements-exam.txt`. If you downloaded a ZIP, these files may be one folder deeper. Install the Microsoft Python extension if you want to select the interpreter in VS Code. Open **Terminal → New Terminal**.

The commands below use a separate virtual environment. They work without activating PowerShell scripts. The verified environment was Python 3.12.16. You can use another installed Python version if it supports all pinned packages.

### 2. Install dependencies and run

**Windows · PowerShell**

```powershell
py --list
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-exam.txt
.\.venv\Scripts\python.exe run_all.py
```

For a machine with Python 3.11 and 3.14, you can select 3.11 explicitly by replacing the second line with `py -3.11 -m venv .venv`. If the Python launcher is unavailable but `python --version` works, use `python -m venv .venv`. If a pinned package is unavailable, use the tested Python 3.12 environment.

**macOS or Linux**

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements-exam.txt
./.venv/bin/python run_all.py
```

For subsequent runs, repeat only the last command. To use the VS Code Run button, open the Command Palette, choose **Python: Select Interpreter**, select the project’s `.venv`, open [run_all.py](run_all.py) and choose **Run Python File in Terminal**.

The [exam requirements](requirements-exam.txt) pin pandas for data handling, NumPy for resampling, SciPy for statistical tests and Matplotlib for plots. Installation requires access to the packages. The analysis runs offline on a CPU. It needs no notebook, external API, trained model or LaTeX installation.

### 3. Confirm the run

```text
P356 synthetic benchmark | checks passed
filtered: 27 pairs, mean 0.515, 95% CI [0.374, 0.659]
inclusive: 30 pairs, mean 0.485, 95% CI [0.349, 0.629]
```

The program writes two files to `results/` and three vector PDFs to `figures/`. Repeating the run replaces these outputs. The raw file and paper remain unchanged. No chart window opens. Open the PDF links below or use your system PDF viewer. To preview this README in VS Code, open it and press **Ctrl+Shift+V** on Windows or **Cmd+Shift+V** on macOS.

## Data and sample sizes

[The input file](data/raw/test_run.jsonl) uses JSON Lines, with one object per task attempt. Each of 30 synthetic identifiers has one practice row and two evaluation rows. We use the [archived input at b52521d](https://github.com/beka5995/procrastination-it-students/blob/b52521d249f8f75de8ca4f9167a331b185c1889e/data/raw/test_run.jsonl). The project data note reports seed 42. The original generator and individual questionnaire responses are unavailable. We can reproduce the analysis from these records, but cannot reconstruct the original random draws.

| Field | Meaning and use |
|---|---|
| `participant_id` | Synthetic identifier used to match two scores, such as P01. |
| `data_origin` | The program requires `synthetic_pilot`. |
| `phase`, `condition` | Separate practice from evaluation and identify focused or interrupted work. |
| `run_order`, `task_id` | Position in the session and exercise label. |
| `cli` | Stored Cognitive Load Index, the primary outcome. Higher values indicate greater perceived load. |
| `completion_time_sec`, `accuracy_pct` | Duration in seconds and accuracy in percent. |
| `context_switches` | Recorded transition count. The file lacks event descriptions. |
| `task_error` | A value of 1 flags a task row. The cause is unspecified. |
| `mental_fatigue`, `procrastination_index` | Additional synthetic fields. They do not supply evidence for the survey questions. |

**Why 57 records become 27 pairs.** Removing 30 practice rows leaves 60 evaluation scores. One focused and two interrupted scores carry flags. The remaining 57 scores include 54 scores from complete pairs and three scores whose partners were removed. All 57 contribute to descriptive summaries. Only the 27 complete pairs contribute to the filtered mean change.

## Figures

### Figure 1 · How records enter each analysis

![Two paths from 90 records to 30 inclusive pairs and 27 filtered pairs](docs/exam-previews/flow.png)

[Open vector PDF](figures/flow.pdf). Follow the upper path to keep all evaluation scores. The lower path excludes the flagged rows before matching. Both start from the same file.

### Figure 2 · Change in cognitive load for each pair

![Thirty changes ordered from lowest to highest, with three flagged pairs marked by crosses](docs/exam-previews/pairs.png)

[Open vector PDF](figures/pairs.pdf). The horizontal axis is rank by change, not participant ID. A point above zero means the interrupted score was higher. Circles mark retained pairs, crosses mark excluded pairs and the dashed line marks the filtered mean. Compare the plot with [pairs.csv](results/pairs.csv), which lists identifiers, differences and inclusion flags.

### Figure 3 · Completion times

![Focused and interrupted completion times with medians and bootstrap intervals](docs/exam-previews/time.png)

[Open vector PDF](figures/time.pdf). Dots represent individual task durations. Diamonds show medians and bars show 95% bootstrap intervals for each median. The medians differ by 105.8 seconds. The groups contain different identifiers, so this is a difference between group medians, not the median extra time per person.

The images embedded here are static previews. The program regenerates the linked vector PDFs used by the paper.

## Results

### Focused baseline and interrupted condition

| Measure | Focused | Interrupted |
|---|---:|---:|
| Evaluation rows before filtering | 30 | 30 |
| Flagged rows | 1 (3.3%) | 2 (6.7%) |
| Unflagged rows used for medians | 29 | 28 |
| Median CLI | 2.230 | 2.715 |
| Median time, seconds | 695.2 | 801.0 |
| Median accuracy | 88.0% | 87.7% |
| Median switch count | 1 | 6 |

### Within-pair comparison

For each identifier, we subtract the focused CLI from the interrupted CLI. For example, P01 has scores of 1.87 and 2.28, giving **2.28 − 1.87 = +0.41**. We average these differences across complete pairs.

| Selection rule | Pairs | Focused mean | Interrupted mean | Mean change | 95% bootstrap interval |
|---|---:|---:|---:|---:|---:|
| Original error filter | 27 | 2.300 | 2.815 | +0.515 | 0.374–0.659 |
| All evaluation scores | 30 | 2.285 | 2.770 | +0.485 | 0.349–0.629 |

The omitted changes were P07 (+0.27), P14 (+0.63) and P23 (−0.25). Their mean was lower than the retained mean. Restoring them reduced the estimate by 0.030 points. This matters because an interruption could itself contribute to a wrong answer. In a human study we would distinguish performance errors from technical loss and keep usable load ratings.

### Statistical methods

- **Primary test.** A one-sided paired t-test evaluates whether mean change exceeds zero at α = 0.05. Testing the paired differences against zero gives t(26) = 6.848 and p = 1.43 × 10⁻⁷. Of the 27 retained changes, 26 were positive.
- **Effect size.** The mean change divided by the sample standard deviation of the changes gives Cohen’s dz = 1.318. The median change was 0.410 and the standard deviation was 0.391.
- **Sensitivity check.** A separate two-sided Wilcoxon signed-rank test examines a location shift under symmetry. It does not replace the primary test of the mean.
- **Uncertainty.** We resample whole paired differences 5,000 times with seed 42 and take the 2.5th and 97.5th percentiles. For Figure 3 we resample each condition separately and calculate medians.

## Validation

[run_all.py](run_all.py) reads the data, calls [the analysis module](src/exam_analysis.py), runs [the automatic checks](scripts/check_exam.py) and then calls [the plotting module](src/exam_figures.py). These checks are specific to the archived dataset.

| Check | What it verifies |
|---|---|
| Known changes of 0, +0.50 and −0.25 | The subtraction has the correct direction and magnitude. |
| Shuffled rows, missing partners and duplicates | Matching uses identifiers, drops incomplete pairs and rejects duplicate scores. |
| Reference values | Counts, medians, paired means, intervals, t, dz and the primary p-value agree with expected values within tolerance. |

For a manual check, open [exam.json](results/exam.json). Compare `table` with the baseline table, `filtered` and `inclusive` with the two paired estimates, and `omitted` with the three excluded identifiers. The `planned_power` field refers to the future study design. It is not a result from the 30 simulated identifiers.

## Troubleshooting

| Symptom | What to do |
|---|---|
| `No suitable Python runtime found` | Run `py --list` and select a listed version. Do not request 3.12 if only 3.11 is installed. |
| `requirements-exam.txt` or `run_all.py` is missing | Open the folder containing both files. Check that the final project has been extracted. |
| `ModuleNotFoundError` | Use the same virtual environment executable for installation and execution. |
| A validation check fails | Compare the raw file with the archived version and confirm the pinned package versions. Keep the failure visible until its cause is understood. |
| The paper shows different results | Use [IEEE_Bekzhan_Nursultan.pdf](paper/IEEE_Bekzhan_Nursultan.pdf). The older Task 4 PDF and Task 3 notebook document earlier stages. |

## Limitations and next steps

The pilot cannot establish population effects, causal links to procrastination or the effectiveness of study habits. The CLI and Procrastination Index require validation. The stored aggregate scores cannot test how individual questionnaire items would be scored.

Before recruiting volunteers, we plan to pilot the exercises, review the questionnaire and preregister the analysis. The design targets 40 complete pairs and allows enrollment of 48 students. Participation would require informed consent and institutional review. We would keep identifying information, message contents and browsing histories out of the repository.

The [LaTeX source](paper/main.tex) contains the references and uses the PDFs in `../figures/`. To rebuild the manuscript separately, run `tectonic main.tex` from `paper/` with Liberation Serif installed. The submitted PDF is available without compiling the source.
