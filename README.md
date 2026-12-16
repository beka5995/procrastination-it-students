# Context Switching in IT Students

**Mashat Bekzhan and Nursultan Sultan**  
Narxoz University · Research Methods

[Research paper](publication/Survey_Paper.pdf) · [Slides](publication/Survey_Pitch.pdf) · [PowerPoint](publication/Survey_Pitch.pptx) · [Survey source and verification](evidence/README.md)

We examined digital distractions during programming, mental load and academic delay using 523 Google Forms submissions. We compared six activities and checked how the associations changed when we set aside uniform response patterns.

## Findings

Notifications had the highest proportion of ratings of 4 or 5 (37.7%). The Friedman test across all five levels showed little evidence of a common ranking among activities (p = 0.791).

| Spearman correlation | All 523 responses | 372 with varied ratings |
|---|---:|---:|
| Distraction frequency and mental load | 0.287 | 0.065 |
| Mental load and delay | 0.212 | −0.033 |
| Mental load and delay excluding Q17 | 0.194 | −0.055 |

The main analysis includes all 151 submissions that used a single rating across all 14 items. The sensitivity check sets those submissions aside. A uniform answer can be genuine. Neither analysis establishes that switching causes delay.

![High ratings for six distractions](analysis/figures/activities.png)
![Sensitivity of the correlations to response patterns](analysis/figures/correlations.png)

## Reproduce the survey analysis

Run these commands from the repository root with Python 3.11 or 3.12 on Windows.

    py -m pip install -r requirements.txt
    py run_all.py

On macOS or Linux use python3 in place of py. The script recreates the [statistical report](analysis/results/grouped.txt) and [figures](analysis/figures/) from [grouped counts](analysis/data/counts.json). The [direct analysis log](analysis/results/metrics.txt) records the independent calculation from the workbook.

## Measures and data checks

The three scores average Q4–9 (frequency), Q10–13 (load) and Q14–17 (delay). We ranked the six distraction ratings within each submission for the Friedman test. Spearman correlations compare score ranks across submissions. We used Holm adjustment for the two main correlations within each sample.

The grouped file contains separate score-pair frequency tables, within-response rank summaries and item variance totals. It excludes timestamps and individual demographic records. We cannot verify unique participation or consent from the export. The combined eligibility and consent column is empty. Keep the source workbook private.

An authorized reviewer can check the grouped inputs in a temporary directory using the original export.

    py analysis/verify_export.py "path/to/export.xlsx"
