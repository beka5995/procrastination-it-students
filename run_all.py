"""Run the public survey analysis from any working directory."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent / "analysis"
if len(sys.argv) != 1:
    sys.exit('Use python analysis/verify_export.py "path/to/export.xlsx" for private verification.')
report = subprocess.check_output(
    [sys.executable, "-X", "utf8", str(root / "statistics_survey.py")],
    encoding="utf-8",
)
print(report, end="")
(root / "results").mkdir(exist_ok=True)
(root / "results" / "grouped.txt").write_text(report, encoding="utf-8")
print("Results saved in analysis/results and analysis/figures.")
