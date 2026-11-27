"""Exact comparison populations; these are descriptive, not probability laws."""

from collections import defaultdict
from fractions import Fraction
from math import gcd
from .common import comps, carry as general_carry, primitive, canon, need

KMAX = 9


def carry(e):
    return general_carry(e, 3)


def run():
    pcs={}
    fractions={}
    stats=defaultdict(lambda: [0,0,Fraction(0),Fraction(0),0])

    def fractions_for(t,S,k,d,D,E):
        key=(t,S,k,d,D,E)
        if key not in fractions:
            pk=(t-1,S,k==2)
            if pk not in pcs:
                pcs[pk]=[carry(P+(1,)) for P in comps(S,t-1)
                         if not (k==2 and all(v==2 for v in P))]
            rs=pcs[pk]
            hits=sum(r%E==0 for r in rs)
            viable=sum(d*r>=D for r in rs)
            fractions[key]=(Fraction(hits,len(rs)) if rs else Fraction(0),
                            Fraction(hits,viable) if viable else Fraction(0),
                            viable<len(rs))
        return fractions[key]

    for K in range(2,KMAX+1):
        for A in range(K+1,2*K):
            D=(1<<A)-3**K
            if D<=0: continue
            for e in comps(A,K):
                if not primitive(e) or canon(e)!=e: continue
                d=D//gcd(D,carry(e))
                for j in range(K):
                    rot=e[j:]+e[:j]
                    for t in range(2,K):
                        P=rot[:t-1]
                        S=sum(P)
                        r=carry(P+(1,))
                        for k in range(1,(3**t+d*r).bit_length()-S):
                            Dp=(1<<(S+k))-3**t
                            if Dp<=0 or Dp>d*r: continue
                            if k==2 and all(v==2 for v in P): continue
                            g=gcd(Dp,d)
                            E=Dp//g
                            tag='cheap' if E==1 else 'full' if g==1 else 'partial_lo' if E<512 else 'partial_hi'
                            f,fc,cut=fractions_for(t,S,k,d,Dp,E)
                            ss=stats[tag]
                            ss[0]+=1
                            ss[1]+=int(r%E==0)
                            ss[2]+=f
                            ss[3]+=fc
                            ss[4]+=cut
        print(K, {k:[v[0],v[1],round(float(v[2]),4),round(float(v[3]),4),v[4]] for k,v in stats.items()},flush=True)

    out={k:dict(n=v[0],hits=v[1],prefix_expectation=str(v[2]),
                conditioned_expectation=str(v[3]),affected_windows=v[4]) for k,v in stats.items()}
    return out
