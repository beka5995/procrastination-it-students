# Context Switching in IT Students
## A Cognitive Load Protocol and Synthetic Pilot

Mashat Bekzhan and Nursultan Sultan · Narxoz University · SCOM3001-ENG-9 · P356

[Final IEEE paper](paper/P356_IEEE.pdf) · [Raw synthetic records](data/raw/test_run.jsonl) · [Full statistics](results/exam.json) · [Pair-level audit](results/pairs.csv)

**Synthetic data only.** We test the RQ2b calculation for interrupted versus focused programming. No students were recruited. The paper appendix describes proposed tasks, timing, scoring and consent procedures. RQ1, RQ2a and RQ3 remain open.

## Reproduce the final paper

Tested on Python 3.12.16. Use an installed Python version compatible with the pinned dependencies. From the repository root run

    python -m pip install -r requirements-exam.txt
    python run_all.py

On Windows with the Python launcher you can use py instead of python (or py -3.11 to select Python 3.11 if installed). No GPU, network access after installation, notebook or model weights are required. Earlier Task 3 scripts and the Task 4 PDF in the original repository are historical. Use the exam requirements separately from the older environment.

| Analysis | Pairs | Focused mean | Interrupted mean | Mean change | 95% paired bootstrap interval |
|---|---:|---:|---:|---:|---:|
| Replicated error filter | 27 | 2.300 | 2.815 | 0.515 | 0.374–0.659 |
| All evaluation scores | 30 | 2.285 | 2.770 | 0.485 | 0.349–0.629 |

## Trace the calculation

1. Remove 30 practice rows from 90 records. Count flags before excluding anything. One focused and two interrupted rows have flags. The remaining 29 and 28 rows supply the descriptive medians in Table I.
2. Match on identifier. Each change equals interrupted CLI minus focused CLI. Three unmatched rows leave 27 complete pairs. Restoring P07, P14 and P23 reduces the mean change by 0.030 points. The flags do not identify the cause of the error.
3. Use a one-sided paired t-test on changes, with t(26) = 6.848, p = 1.43e-7 and Cohen's dz = 1.318. A separate two-sided signed-rank check examines location under symmetry. Resample intact differences 5,000 times with seed 42. Time intervals resample each condition separately.
4. [Checks](scripts/check_exam.py) generate zero, positive and negative shifts, shuffle rows, remove a partner, reject duplicate cells and verify paper values. A failure stops the run. [Analysis](src/exam_analysis.py) and [plotting](src/exam_figures.py) regenerate the outputs.

[Pipeline](figures/flow.pdf) · [Paired CLI](figures/pairs.pdf) · [Completion times](figures/time.pdf)

The input is frozen at commit b52521d. Its data note reports seed 42, but the original generator and item responses are unavailable. The generated test cases validate pairing independently. They cannot reproduce the original random draws. Never upload identifiable student data.

For the optional paper build, run tectonic main.tex inside paper with Liberation Serif installed. The analysis itself does not require TeX.
