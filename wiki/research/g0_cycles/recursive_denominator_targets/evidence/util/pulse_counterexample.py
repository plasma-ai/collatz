"""Rebuild all literal zero/one-pulse targets, pruning only illegal exponents.
No weight identities or residue dynamic program are used.
"""
from math import gcd
from .literal import N,D,require,rank

def check_pulse_counterexample():
    w0=tuple(map(int,'112111121212222222222')); k=len(w0); d=D(w0);g=gcd(N(w0),d)
    rows=[]
    for rot in range(k):
        w=w0[rot:]+w0[:rot];base=N(w);counts=[]
        choices=[[None]*k]
        choices[0][0]=[1]
        for i in range(1,k):choices[0][i]=[0,1]
        for q in range(1,k-2):
            if w[q]!=2:continue
            cs=[[1] for _ in range(k)];cs[q]=[2]
            for i in range(q+2,k):cs[i]=[0,1]
            choices.append(cs)
        m=hit=0
        for cs in choices:
            # i is next height to choose; h is H_(i-1). The numerator includes letters through i-2.
            todo=[(1,1,0,0,False)]
            while todo:
                i,h,nt,ss,nb=todo.pop()
                if i==k:
                    e=w[-1]+1-h
                    if e<1:continue
                    nn=3*nt+2**ss
                    require(ss+e==sum(w),'same total')
                    if (nb or e>=3) and nn<base:
                        m+=1;hit+=(nn%g==0)
                    continue
                for hh in cs[i]:
                    e=w[i-1]+hh-h
                    if e<1:continue
                    todo.append((i+1,hh,3*nt+2**ss,ss+e,nb or e>=3))
        require(hit==0,('unexpected admitted profile',rot,hit))
        rows.append(dict(rotation=rot,legal_decreasing_nonbinary=m,admitted=hit))
    t=(2,3,1,3,3,5,3)+(1,)*14
    require(len(t)==k and sum(t)==sum(w0) and gcd(N(t),d)==g and rank(t)<rank(w0),'full-cell repair')
    out=dict(source=w0,N=N(w0),D=d,G=g,rotations=rows,target=t,target_N=N(t),target_gcd=gcd(N(t),d),source_rank=rank(w0),target_rank=rank(t))
    return out
