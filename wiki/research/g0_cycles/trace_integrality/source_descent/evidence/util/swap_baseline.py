"""Exact comparison populations; these are descriptive, not probability laws."""

from collections import defaultdict
from fractions import Fraction
from math import gcd
from .common import comps, carry as general_carry, primitive, canon, need

KMAX = 9


def carry(e):
    return general_carry(e, 3)


def run():
    stats=defaultdict(lambda:[0,0,Fraction(0),Fraction(0)])
    by_E=defaultdict(lambda:[0,0,Fraction(0),Fraction(0)])
    sources=0
    examples=[]
    for K in range(2,10):
        for A in range(K+1,2*K):
            D=(1<<A)-3**K
            if D<=0: continue
            words=list(comps(A,K))
            groups=defaultdict(list)
            for w in words:
                groups[tuple(sorted(w))].append(carry(w))
            cache={}
            for e in words:
                if canon(e)!=e or not primitive(e): continue
                sources+=1
                r=carry(e)
                d=D//gcd(D,r)
                E=D//gcd(D,d)
                if E==1: continue
                key=(tuple(sorted(e)),E)
                if key not in cache:
                    rs=groups[key[0]]
                    H=sum(v%E==0 for v in rs)
                    N=len(rs)
                    need(H>=K, 'source rotations included in cell population')
                    cache[key]=(H,N)
                H,N=cache[key]
                old=Fraction(H,N)
                new=Fraction(H-K,N-K) if N>K else Fraction(0)
                for i in range(1,K):
                    for j in range(i+1,K+1):
                        w=e[i:j]+e[:i]+e[j:]
                        if canon(w)==e: continue
                        ok=carry(w)%E==0
                        tag='lo' if E<8 else 'hi'
                        for st in (stats[tag],by_E[E]):
                            st[0]+=1
                            st[1]+=int(ok)
                            st[2]+=old
                            st[3]+=new
                        if ok and E>=8 and len(examples)<10:
                            examples.append(dict(source=e,d=d,E=E,target=w,old=str(old),new=str(new)))
        print(K,{k:[v[0],v[1],float(v[2]),float(v[3])] for k,v in stats.items()},flush=True)

    def record(v):
        return dict(n=v[0],hits=v[1],old=str(v[2]),corrected=str(v[3]))
    out=dict(sources=sources,stats={k:record(v) for k,v in stats.items()},
             by_E={k:record(v) for k,v in by_E.items()},examples=examples)
    return out
