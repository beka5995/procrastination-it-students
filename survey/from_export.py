"""Rebuild descriptive statistics, rank tests and figures from a private survey export."""
from pathlib import Path
import sys, numpy as np, openpyxl, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import spearmanr, friedmanchisquare
root=Path(__file__).resolve().parent
for name in ('results','figures'): (root/name).mkdir(exist_ok=True)
src=Path(sys.argv[1]) if len(sys.argv)>1 else root/'survey.xlsx'
if not src.exists(): sys.exit('Provide the Google Forms export as survey.xlsx or pass its path.')
rows=list(openpyxl.load_workbook(src,read_only=True,data_only=True).active.values)[1:]
x=np.asarray([r[5:19] for r in rows],float)
if x.shape[1]!=14 or not np.isin(x,[1,2,3,4,5]).all():raise ValueError('Expected complete ratings 1–5 in columns F:S.')
out=[]
def log(*args): out.append(' '.join(map(str,args)))
log('Submissions',len(rows),'blank screen',sum(r[1] is None for r in rows),'20–21',sum(r[2]=='20–21' for r in rows),'year 3',sum(r[3]=='3rd year' for r in rows))
keep=np.ptp(x,axis=1)>0
log('Constant ratings by value 1–5',np.bincount(x[~keep,0].astype(int),minlength=6)[1:])
log('Q4–17 means',x.mean(0),'ratings 4 or 5',(x>=4).sum(0))
corr=[]
for name,a in [('All',x),('Varied',x[keep])]:
 log(name,len(a))
 scores=[]
 for label,b in zip(['Frequency','Load','Delay'],[a[:,:6],a[:,6:10],a[:,10:]]):
  k=b.shape[1];v=b.mean(1);scores.append(v)
  log(label,'mean SD alpha',v.mean(),v.std(ddof=1),k/(k-1)*(1-b.var(0).sum()/b.sum(1).var()))
 q,p=friedmanchisquare(*a[:,:6].T);log('Friedman Q p W',q,p,q/(5*len(a)))
 tests=[spearmanr(scores[i],scores[1]) for i in [0,2]]
 corr.append([t.statistic for t in tests])
 for label,t in zip(['Frequency–load','Delay–load'],tests):
  log(label,'rho p Holm',t.statistic,t.pvalue,min(1,max(t.pvalue,2*min(z.pvalue for z in tests))))
 log('Delay without Q17 vs load',spearmanr(a[:,10:13].mean(1),scores[1]))
(root/'results/metrics.txt').write_text('\n'.join(out),encoding='utf8')
print(*out,sep='\n')
def save(name):
 plt.tight_layout()
 for fmt in ['pdf','png']: plt.savefig(root/f'figures/{name}.{fmt}',dpi=300,metadata={'CreationDate':None} if fmt=='pdf' else None)
 plt.close()
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(4.3,2.8))
v=(x[:,:6]>=4).mean(0)*100
bars=ax.barh(['Messages','Notifications','Tabs','Websites','Media','Social feeds'],v,color='#08796F')
ax.bar_label(bars,fmt='%.1f%%',padding=3);ax.set_xlim(0,46);ax.invert_yaxis();ax.set_xlabel('Responses with a rating of 4 or 5 (%)')
save('activities')
fig,ax=plt.subplots(figsize=(4.3,2.6))
for j,(name,color) in enumerate(zip(['All','Varied'],['#08796F','#AC4827'])):
 bars=ax.barh(np.arange(2)+.32*j,corr[j],height=.27,color=color,label=name)
 ax.bar_label(bars,fmt='%.3f',padding=3)
ax.set_yticks([.16,1.16],['Frequency\nvs. load','Delay\nvs. load']);ax.invert_yaxis();ax.axvline(0,color='grey',lw=.7);ax.set_xlim(-.14,.41);ax.set_xlabel('Spearman correlation');ax.legend(loc='lower right',fontsize=8)
save('correlations')
