# Survey source check

[Google Forms summary](forms_summary.png) · [Excel summary as CSV](excel_summary.csv)

| Measure | Google Forms | Excel export |
|---|---:|---:|
| Submissions | 523 | 523 |
| Age 20–21 | 69.6% | 364 / 523 = 69.6% |
| Third year | 42.4% | 222 / 523 = 42.4% |

The screenshot shows aggregate counts. The spreadsheet contains 523 response rows and one header. All 14 ratings were present on each row, including 151 rows with one rating throughout. Those rows remain in the main analysis. The combined consent and eligibility column was blank in the workbook. These checks cannot establish identity, independent participation or consent.

### Independent check with authorized access

From the repository root, run the following locally with the original workbook outside the repository.

    python survey/verify_export.py "path/to/export.xlsx"

The script compares the three summary counts and regenerates the grouped analysis inputs in a temporary directory. A SHA-256 digest identifies the exact workbook checked. Saving the spreadsheet again may change the digest without changing responses.

Original workbook SHA-256
`14c3cfa517f32c0bf5edf0435d2eec8fe961df72516c815cf61c024600be5544`

The public analysis uses grouped counts. Run `python survey/run_all.py` from the repository root to regenerate the statistics and charts without the workbook.
