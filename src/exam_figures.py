from .exam_analysis import ci
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'font.size': 8, 'pdf.fonttype': 42, 'axes.spines.top': False, 'axes.spines.right': False})

def render(folder, y, all_d, d):
    folder.mkdir(exist_ok=True)
    blue, teal = ('#173957', '#00796b')
    fig, ax = plt.subplots(figsize=(3.48, 1.38))
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis('off')

    def box(a, b, s, c=blue):
        ax.text(a, b, s, ha='center', va='center', color='white', bbox=dict(boxstyle='round,pad=.36', fc=c, ec='none'))

    def arrow(a, b, c, e):
        ax.annotate('', (c, e), (a, b), arrowprops=dict(arrowstyle='->', color=blue))
    box(0.16, 0.8, '90 records')
    box(0.51, 0.8, '60 task rows')
    box(0.84, 0.8, '30 pairs', teal)
    arrow(0.31, 0.8, 0.352, 0.8)
    arrow(0.67, 0.8, 0.75, 0.8)
    box(0.51, 0.21, '57 unflagged')
    box(0.84, 0.21, '27 pairs', teal)
    arrow(0.67, 0.21, 0.75, 0.21)
    arrow(0.51, 0.67, 0.51, 0.35)
    ax.text(0.16, 0.5, 'Remove 30\npractice rows', ha='center', va='center')
    ax.text(0.54, 0.51, 'Exclude 3 flags', va='center')
    fig.tight_layout(pad=0.05)
    fig.savefig(folder / 'flow.pdf', metadata={'CreationDate': None})
    fig, ax = plt.subplots(figsize=(3.48, 1.87))
    for i, (idx, v) in enumerate(all_d.sort_values().items()):
        keep = idx in d.index
        ax.vlines(i, 0, v, color=teal if keep else blue, lw=1)
        ax.plot(i, v, 'o' if keep else 'X', ms=3.4 if keep else 5, color=teal if keep else blue)
    ax.axhline(0, color=blue, lw=0.7)
    ax.axhline(d.mean(), ls='--', color=blue, lw=1)
    ax.set(xticks=[0, 9, 19, 29], xticklabels=[1, 10, 20, 30], xlabel='Pair rank by change', ylabel='CLI change (points)', ylim=(-0.36, 1.4))
    ax.text(0, 1.08, f'Filtered mean  {d.mean():+.3f}', color=blue)
    fig.tight_layout(pad=0.35)
    fig.savefig(folder / 'pairs.pdf', metadata={'CreationDate': None})
    fig, ax = plt.subplots(figsize=(3.48, 1.34))
    for i, (c, g) in enumerate(y.groupby('condition')):
        a = g.completion_time_sec
        ax.scatter(a, np.random.default_rng(9).uniform(-0.15, 0.15, len(a)) + 1 - i, s=8, color='#8197aa')
        ax.plot(ci(a, np.median), [1 - i] * 2, lw=2, color=blue)
        ax.plot(np.median(a), 1 - i, 'D', ms=5, color=teal)
    ax.set(yticks=[1, 0], yticklabels=['Focused (29)', 'Interrupted (28)'], ylim=(-0.46, 1.48), xlabel='Completion time (s)')
    fig.tight_layout(pad=0.35)
    fig.savefig(folder / 'time.pdf', metadata={'CreationDate': None})
    plt.close('all')
