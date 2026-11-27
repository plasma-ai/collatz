"""Finite rational smoothing, with exact denominator comparisons."""

from math import gcd
from .common import carry, canon, need, primitive
from .heights import height_caps


def smooth(e):
    K=len(e); A=sum(e); D=(1<<A)-3**K
    need(D>0 and A<2*K,'nontrivial positive density')
    initial=e; trace=[]; seen=set()
    while True:
        e=tuple(e)
        need(e not in seen,'strict descent cannot revisit a word')
        seen.add(e)
        n=[carry(e[i:]+e[:i],3) for i in range(K)]
        den=D//gcd(D,n[0])
        trace.append(dict(e=e,denominator=den,min=min(n),max=max(n)))
        if max(n)<=2*min(n): break
        r=height_caps(n)
        v=tuple(e[i]+r[i]-r[(i+1)%K] for i in range(K))
        need(min(v)>=1 and sum(v)==A,'canonical projection valid')
        nn=[carry(v[i:]+v[:i],3) for i in range(K)]
        need(max(nn)<max(n),'strict maximum of all carry numerators')
        if min(n)>D:
            need(set(v)<={1,2},'unit forcing below every rational state gives binary target')
        e=v
    g=gcd(K,A); t=K//g; a=A//g
    need(e[:t]*g==e and primitive(e[:t]),'terminal primitive counts')
    mech=tuple(1+(((i+1)*(a-t))//t-(i*(a-t))//t) for i in range(t))
    need(canon(e[:t])==canon(mech),'terminal balanced necklace')
    need(den==(1<<a)-3**t,'exact terminal reduced denominator')
    return dict(initial=initial,trace=trace)
