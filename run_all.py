"""Run from any directory with Python 3.12 and requirements-exam.txt."""
import json
from pathlib import Path
import pandas as pd
from src.exam_analysis import analyze
from src.exam_figures import render
from scripts.check_exam import check

ROOT = Path(__file__).resolve().parent


def main():
    raw = pd.read_json(ROOT / "data/raw/test_run.jsonl", lines=True)
    report, valid, all_delta, retained = analyze(raw)
    check(report)
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    render(ROOT / "figures", valid, all_delta, retained)
    (results / "exam.json").write_text(
        json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    pd.DataFrame({"delta_cli": all_delta, "retained": all_delta.index.isin(retained.index)}
                 ).to_csv(results / "pairs.csv", float_format="%.2f")
    print("P356 synthetic benchmark | checks passed")
    for key in ("filtered", "inclusive"):
        item = report[key]
        print(f"{key}: {item['n']} pairs, mean {item['mean']:.3f}, "
              f"95% CI [{item['ci95'][0]:.3f}, {item['ci95'][1]:.3f}]")


if __name__ == "__main__":
    main()
