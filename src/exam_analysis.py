"""Reproduce the fixed synthetic P356 benchmark."""
import numpy as np
import pandas as pd
from scipy import stats


def ci(values, statistic=np.mean):
    samples = np.random.default_rng(42).choice(values, (5000, len(values)))
    return np.quantile(statistic(samples, axis=1), [.025, .975]).tolist()


def differences(rows):
    wide = rows.pivot(index="participant_id", columns="condition", values="cli")
    return (wide.interrupted - wide.focused).dropna()


def paired(rows):
    delta = differences(rows)
    test = stats.ttest_1samp(delta, 0, alternative="greater")
    matched = rows[rows.participant_id.isin(delta.index)]
    return dict(n=len(delta), means=matched.groupby("condition").cli.mean().to_dict(),
                mean=delta.mean(), median=delta.median(), sd=delta.std(),
                dz=delta.mean()/delta.std(), ci95=ci(delta), t=test.statistic,
                p_greater=test.pvalue, positive=int((delta > 0).sum()),
                signed_rank_p_two_sided=stats.wilcoxon(delta.round(8)).pvalue)


def analyze(raw):
    if not raw.data_origin.eq("synthetic_pilot").all():
        raise ValueError("Use only the archived synthetic input.")
    rows = raw.query("phase == 'evaluation'").copy()
    if len(raw) != 90 or len(rows) != 60 or raw.phase.eq("warmup").sum() != 30:
        raise ValueError("Unexpected phase counts")
    valid = rows[rows.task_error == 0]
    table = {}
    for name, group in rows.groupby("condition"):
        clean = group[group.task_error == 0]
        table[name] = dict(total=len(group), flags=int(group.task_error.sum()),
                           retained=len(clean), cli=clean.cli.median(),
                           seconds=clean.completion_time_sec.median(),
                           time_ci95=ci(clean.completion_time_sec, np.median),
                           accuracy=clean.accuracy_pct.median(),
                           switches=clean.context_switches.median())
    all_d = differences(rows)
    kept = differences(valid)
    report = dict(origin="synthetic_pilot", raw=len(raw), warmups=len(raw)-len(rows),
                  table=table, filtered=paired(valid), inclusive=paired(rows),
                  omitted=all_d.drop(kept.index).to_dict(),
                  mean_shift=kept.mean()-all_d.mean(),
                  correlation=rows.pivot(index="participant_id", columns="condition",
                                         values="cli").corr().iloc[0, 1],
                  planned_power=stats.nct.sf(stats.t.ppf(.95, 39), 39, .4*np.sqrt(40)))
    return report, valid, all_d, kept
