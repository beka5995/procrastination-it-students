# Context Switching in IT Students
## A survey of distraction, mental load and delay

Mashat Bekzhan and Nursultan Sultan • Narxoz University • SCOM3001-ENG-9

[Survey source check](evidence/README.md) · [Paper](paper/Survey_Paper.pdf) · [Pitch](Survey_Pitch.pdf) · [PowerPoint](Survey_Pitch.pptx) · [Analysis log](results/metrics.txt)

We collected 523 responses through a Google Forms survey of IT students. No synthetic observations were included. In the full sample, frequent digital distractions went with higher self-reported mental load. The estimated association was sensitive to uniform response patterns. This cross-sectional study cannot identify causal effects or verify unique respondents.

| Spearman correlation | All 523 | 372 with varied ratings |
|---|---:|---:|
| Frequency and load | 0.287 | 0.065 |
| Load and delay | 0.212 | −0.033 |
| Load and delay without Q17 | 0.194 | −0.055 |

![Activity ratings](figures/activities.png)
![Sensitivity analysis](figures/correlations.png)

### Reproduce the analysis
From this folder in a Python 3.11 or 3.12 virtual environment run

    python -m pip install -r requirements.txt
    python run_all.py

The script reconstructs the rank tests, means, sample standard deviations, internal consistency and both figures from counts.json. Compare console output with results/grouped.txt. No model training or weights are involved.

### Source and methods
The Google Forms counter and the export both show 523 submissions. A–E contain timestamp, combined eligibility/consent, age, year and field. F–K cover six distractions, L–O cover mental load and P–S cover academic delay. Ratings range from 1 through 5. All were complete. The main analysis retains every row. A sensitivity check excludes 151 rows with a single value across F–S. This rule does not identify invalid respondents.

Each sample in counts.json contains two separate frequency tables of [score sum, load sum, count], within-response rank totals and centered rank sum of squares, a third table excluding Q17, and sums of item variances. The items entry contains item means, high rating counts and uniform-response counts. Spearman ranks of sums match ranks of averages. Multiplying the squared deviations of activity rank totals from 3.5n by five and dividing their sum by the centered rank sum of squares gives the tie-adjusted Friedman statistic. Holm adjustment covers two primary correlations per sample.

### Private verification
With authorized access to the original spreadsheet, run the following in a separate copy. The first command updates metrics.txt. The second rebuilds counts.json and both figures.

    python from_export.py "path/to/export.xlsx"
    python run_all.py "path/to/export.xlsx"

Keep the workbook outside this directory. Demographics are descriptive and can be checked only against the source export. The eligibility and consent column is blank throughout. Verify consent and permission to share derived results before external release.
