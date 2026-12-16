"""Check a private workbook in a temporary directory without changing the repository."""
from pathlib import Path
import tempfile, sys, subprocess, shutil, hashlib, json
import openpyxl
root = Path(__file__).resolve().parent
if len(sys.argv) != 2:
    sys.exit('Usage: python analysis/verify_export.py "path/to/export.xlsx"')
src = Path(sys.argv[1]).resolve()
rows = list(openpyxl.load_workbook(src, read_only=True, data_only=True).active.values)[1:]
values = [len(rows), sum((r[2] == '20–21' for r in rows)), sum((r[3] == '3rd year' for r in rows))]
print('SHA-256:', hashlib.sha256(src.read_bytes()).hexdigest())
print('Responses, age 20–21, third year:', values)
if values != [523, 364, 222]:
    sys.exit('Summary counts differ from the checked export.')
with tempfile.TemporaryDirectory() as temp:
    script = Path(temp) / 'statistics_survey.py'
    shutil.copy(root / script.name, script)
    subprocess.run([sys.executable, str(script), str(src)], check=True, stdout=subprocess.DEVNULL)
    if json.loads((script.parent / 'data/counts.json').read_text()) != json.loads((root / 'data/counts.json').read_text()):
        sys.exit('Grouped data differ.')
print('PASS: summary counts and grouped analysis inputs agree.')
