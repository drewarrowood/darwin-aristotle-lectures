# Plate I: chance variation, regular result. Deterministic haploid selection + Wright-Fisher
# simulations of new variants. Seeded; rerun gives the same figure.
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10})
fig,axs=plt.subplots(1,3,figsize=(15,5.2),gridspec_kw={'width_ratios':[1,1.15,0.9]})
paper='#f6f1e4'; ink='#2b2118'
fig.patch.set_facecolor(paper)
for a in axs: a.set_facecolor(paper)
# A deterministic
ax=axs[0]
def step(p,w1,w2): return p*w1/(p*w1+(1-p)*w2)
for s,ls in [(0.10,'-'),(0.05,'--'),(0.01,':')]:
    p=[0.01]
    for g in range(600): p.append(step(p[-1],1+s,1.0))
    ax.plot(p,ls,color=ink,lw=1.6,label=f'favoured type 1+{s:g} : 1')
ax.axhline(1,color='grey',lw=.6)
ax.set_xlabel('generation'); ax.set_ylabel('frequency of the favoured variant, p')
ax.set_title('A. Selection alone: the same rise every time',fontsize=11)
ax.legend(frameon=False,fontsize=8.5,loc='center left',bbox_to_anchor=(0.3,0.45))
ax.text(5,0.92,"p' = p·w₁ / (p·w₁ + (1−p)·w₂)",fontsize=9.5)
# B stochastic: N=500 haploid, new variant at 1 copy, s=0.05
ax=axs[1]
rng=np.random.default_rng(1859)
N=500; s=0.05; runs=200; G=400; fixed=0
for r in range(runs):
    n=1; traj=[n/N]
    for g in range(G):
        p=n/N; pp=step(p,1+s,1.0); n=rng.binomial(N,pp); traj.append(n/N)
        if n==0 or n==N: traj+= [n/N]*(G-g-1); break
    if traj[-1]==1: fixed+=1; ax.plot(traj,color=ink,lw=1.0,alpha=.85)
    else: ax.plot(traj,color='#a0522d',lw=.8,alpha=.35)
ax.set_xlabel('generation'); ax.set_ylim(-.02,1.02)
ax.set_title(f'B. {runs} new variants, each arising by chance',fontsize=11)
ax.text(140,0.40,f'{fixed} of {runs} spread to fixation (dark)\n{runs-fixed} lost by chance while rare (brown,\nhugging the bottom edge)\nexpected about 2s ≈ {2*s:.0%} for s = {s}\npopulation N = {N}',fontsize=8.5,
        bbox=dict(fc=paper,ec='grey',lw=.5))
# C blending vs particulate
ax=axs[2]
g=np.arange(0,9)
ax.plot(g,1/2**g,'o-',color='#a0522d',label='blending: deviation halves each\ngeneration (Jenkin 1867)')
pp=[0.05]
for i in range(8): pp.append(step(pp[-1],1.3,1.0))
ax.plot(g,pp,'s-',color=ink,label='particulate: the variant is kept whole;\nits frequency rises (s = 0.3)')
ax.set_xlabel('generation'); ax.set_ylim(0,1.05); ax.set_ylabel('blended deviation, or allele frequency'); ax.set_ylabel('blended deviation, or allele frequency')
ax.set_title('C. Why heredity matters',fontsize=11)
ax.legend(frameon=False,fontsize=8,loc='center right')
for a in axs:
    for sp in ['top','right']: a.spines[sp].set_visible(False)
fig.suptitle('Plate I. Chance in the origin of variants, regularity in their fate',fontsize=13,color=ink,y=0.99)
fig.text(0.5,0.005,'Drawn for these lectures (Python/matplotlib, seed 1859). A: deterministic one-locus haploid model, the model checked in Lean. '
 'B: Wright–Fisher simulation, each run starting from one copy. C: a blended deviation against a particulate allele.',ha='center',fontsize=8.2,color=ink)
plt.tight_layout(rect=[0,0.03,1,0.95])
plt.savefig('../plate-1-chance-and-regularity.png',dpi=150,facecolor=paper)
print('fixed',fixed)
