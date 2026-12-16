"""Rebuild grouped survey statistics and figures. Use verify_export.py for private workbooks."""
import sys, json, pathlib
import numpy as np
from scipy.stats import spearmanr, friedmanchisquare, rankdata, chi2
from collections import Counter
root = pathlib.Path(__file__).resolve().parent
(root / 'data').mkdir(exist_ok=True)
if len(sys.argv) > 1:
    import openpyxl
    rows = list(openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True).active.values)[1:]
    x = np.array([r[5:19] for r in rows], float)
    if x.ndim != 2 or x.shape[1] != 14 or (not np.isin(x, [1, 2, 3, 4, 5]).all()):
        raise ValueError('Expected 14 complete ratings in columns F:S')
    data = {}
    for key, a in [('All', x), ('Varied', x[np.ptp(x, axis=1) > 0])]:
        u, v, w = [b.sum(axis=1).astype(int) for b in (a[:, :6], a[:, 6:10], a[:, 10:])]
        data[key] = [sorted(([int(i), int(j), n] for (i, j), n in Counter(zip(b, v)).items())) for b in (u, w)]
        ranks = rankdata(a[:, :6], axis=1)
        data[key].append([ranks.sum(axis=0).tolist(), float(((ranks - 3.5) ** 2).sum())])
        short = a[:, 10:13].sum(1).astype(int)
        data[key].append(sorted(([int(i), int(j), n] for (i, j), n in Counter(zip(short, v)).items())))
        data[key].append([b.var(0).sum() for b in [a[:, :6], a[:, 6:10], a[:, 10:]]])
        print('Direct', friedmanchisquare(*a[:, :6].T), spearmanr(u, v), spearmanr(v, w))
    data['items'] = [x.mean(0).tolist(), (x >= 4).sum(0).tolist(), np.bincount(x[~(np.ptp(x, axis=1) > 0), 0].astype(int), minlength=6)[1:].tolist()]
    (root / 'data/counts.json').write_text(json.dumps(data))
data = json.loads((root / 'data/counts.json').read_text())
means, high, constant = data.pop('items')
print('Means', means, 'top ratings', high, 'uniform', constant)
corr = []
for key, (first, second, (totals, ss), short, var) in data.items():
    n = sum((t[2] for t in first))
    q = 5 * sum(((r - 3.5 * n) ** 2 for r in totals)) / ss
    print(key, n, 'Friedman', q, chi2.sf(q, 5), 'W', q / (5 * n))
    tests = []
    for table in (first, second):
        i, j, k = np.array(table).T
        tests.append(spearmanr(i.repeat(k), j.repeat(k)))
    p = [t.pvalue for t in tests]
    corr.append([t.statistic for t in tests])
    i, j, k = np.array(short).T
    print('Delay without Q17', spearmanr(i.repeat(k), j.repeat(k)))
    for b, col, size, variance in zip([first, first, second], [0, 1, 0], [6, 4, 4], var):
        z = np.array(b)
        score = z[:, col].repeat(z[:, 2])
        print('Mean SD alpha', score.mean() / size, score.std(ddof=1) / size, size / (size - 1) * (1 - variance / score.var()))
    for label, t in zip(['Frequency vs load', 'Delay vs load'], tests):
        print(label, t, 'Holm', min(1, max(2 * min(p), t.pvalue)))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
(root / 'figures').mkdir(exist_ok=True)
def save(name):
    plt.tight_layout()
    for fmt in ['pdf', 'png']:
        plt.savefig(root / f'figures/{name}.{fmt}', dpi=300, metadata={'CreationDate': None} if fmt == 'pdf' else None)
    plt.close()
plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(figsize=(4.3, 2.8))
v = np.array(high[:6]) / sum((t[2] for t in data['All'][0])) * 100
bars = ax.barh(['Messages', 'Notifications', 'Tabs', 'Websites', 'Media', 'Social feeds'], v, color='#08796F')
ax.bar_label(bars, fmt='%.1f%%', padding=3)
ax.set_xlim(0, 46)
ax.invert_yaxis()
ax.set_xlabel('Responses with a rating of 4 or 5 (%)')
save('activities')
fig, ax = plt.subplots(figsize=(4.3, 2.6))
for j, (name, color) in enumerate(zip(['All', 'Varied'], ['#08796F', '#AC4827'])):
    bars = ax.barh(np.arange(2) + 0.32 * j, corr[j], height=0.27, color=color, label=name)
    ax.bar_label(bars, fmt='%.3f', padding=3)
ax.set_yticks([0.16, 1.16], ['Frequency\nvs. load', 'Delay\nvs. load'])
ax.invert_yaxis()
ax.axvline(0, color='grey', lw=0.7)
ax.set_xlim(-0.14, 0.41)
ax.set_xlabel('Spearman correlation')
ax.legend(loc='lower right', fontsize=8)
save('correlations')
