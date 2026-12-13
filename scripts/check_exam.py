"""Regression checks against the paper and independent paired test cases."""
import numpy as np
import pandas as pd
from src.exam_analysis import differences


def fixture(effect):
    """Generate independent test inputs without reconstructing the original data."""
    base = pd.DataFrame({"participant_id": range(10), "cli": np.arange(10)/4+1})
    return pd.concat([base.assign(condition="focused"),
                      base.assign(condition="interrupted", cli=base.cli + effect)])


def check(report):
    for effect in (0, .5, -.25):
        rows = fixture(effect).sample(frac=1, random_state=7)
        np.testing.assert_allclose(differences(rows), effect)
        np.testing.assert_equal(len(differences(rows.iloc[1:])), 9)
    try:
        differences(pd.concat([rows, rows.iloc[:1]]))
    except ValueError:
        pass
    else:
        raise ValueError("Duplicate scores were accepted")
    for key, expected in [
        ("filtered", [27, .515185, .37369444, .65852778, 2.300, 2.815185]),
        ("inclusive", [30, .485333, .34898333, .62900833, 2.285, 2.770333])
    ]:
        item = report[key]
        np.testing.assert_allclose(
            [item["n"], item["mean"], *item["ci95"], item["means"]["focused"],
             item["means"]["interrupted"]], expected, atol=1e-6)
    for name, expected in [("focused", [30, 1, 29, 2.23, 695.2, 88, 1]),
                           ("interrupted", [30, 2, 28, 2.715, 801, 87.7, 6])]:
        fields = ["total", "flags", "retained", "cli", "seconds", "accuracy", "switches"]
        np.testing.assert_allclose([report["table"][name][f] for f in fields], expected)
    a = report["filtered"]
    np.testing.assert_allclose([a["t"], a["dz"], a["p_greater"]],
                               [6.848249, 1.317946, 1.432526e-7], rtol=1e-6)
