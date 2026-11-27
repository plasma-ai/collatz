"""Exact whole-source tail/one-run quotients, at original closing divisor."""
from math import gcd
from .literal import N,D,F,root,require

def describe(w):
    w=root(tuple(w));k=len(w);d=D(w);g=gcd(N(w),d);delta=d//g
    require(d>0 and min(w)==1 and max(w)==2,'nonconstant positive binary source')
    valleys=[]
    for i in range(k):
        if w[i]!=1 or w[i-1]!=2:continue
        r=n=0
        while w[(i+r)%k]==1:r+=1
        while w[(i-n-1)%k]==2:n+=1
        v=w[i:]+w[:i];nn=N(v);p=v[:-n];c=N(p)-D(p)
        require(nn-d==3**n*c,'complete divisor tail transport')
        require(c%(2*g)==0 and (nn+d)%(2**(r+1)*g)==0,'integer reduced-forcing quotients')
        tt=c//(2*g);hh=(nn+d)//(2**(r+1)*g)
        require(tt>0 and hh>0 and tt%2==1 and hh%2==1,'positive odd reduced-forcing quotients')
        require((tt+delta)%3==0 and (2**r*hh-delta)%3==0,'unit-forcing residue transport')
        require(gcd(c//2,d)==g,'exact full-gcd transport')
        valleys.append(dict(index=i,r=r,previous_n=n,N=nn,C=c,T=tt,H=hh,t=str(F(tt,delta)),h=str(F(hh,delta))))
    for j,v in enumerate(valleys):
        nxt=valleys[(j+1)%len(valleys)]
        require(2**v['r']*v['H']-3**v['previous_n']*v['T']==delta,'valley difference')
        require(3**v['r']*v['H']-4**nxt['previous_n']*nxt['T']==delta,'peak difference')
    return dict(source=''.join(map(str,w)),K=k,A=sum(w),D=d,G=g,delta=delta,valleys=valleys,
        passes_size=all(v['T']>=delta and v['H']>=delta for v in valleys),
        passes_strong_size=all(v['T']>=5*delta and v['H']>=(5 if v['r']%2 else 1)*delta for v in valleys))
