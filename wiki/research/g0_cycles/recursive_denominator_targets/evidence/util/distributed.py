"""First test: replace each maximal two-run by any balanced word, keeping one-runs.
A residue/strictness DP is complete for divisibility by the full source gcd.
It is not complete for rejecting extra target gcd factors after one witness per state.
"""
from math import gcd
from .literal import N,D,cell,root,rank,require

def run(w):
    w=root(w);k=len(w);cut=next(i for i in range(k) if w[i]==1 and w[i-1]==2);w=w[cut:]+w[:cut]
    g=gcd(N(w),D(w));pieces=[];j=0
    while j<k:
        h=j
        while j<k and w[j]==w[h]:j+=1
        p=w[h:j];pieces.append((p,(tuple(cell(len(p),2*len(p))) if p[0]==2 else (p,))))
    states={(0,False):()};total=0;layers=[]
    for source,opts in pieces:
        nd={};factor=pow(3,len(source),g);two=pow(2,total,g)
        terms=[(N(t)%g,max(t)>2,t) for t in opts]
        for (res,strict),pref in states.items():
          for nn,nb,t in terms:
            key=((factor*res+two*nn)%g,strict or nb)
            if key not in nd:nd[key]=pref+t
        states=nd;total+=sum(source);layers.append(len(states))
    t=states.get((0,True));rec=dict(source=w,N=N(w),D=D(w),G=g,pieces=[p for p,_ in pieces],layer_sizes=layers,target=t)
    if t:
        require((len(t),sum(t))==(len(w),sum(w)) and N(t)%g==0 and rank(t)<rank(w),'distributed target')
        rec.update(target_gcd=gcd(N(t),D(t)),source_rank=rank(w),target_rank=rank(t))
    return rec
