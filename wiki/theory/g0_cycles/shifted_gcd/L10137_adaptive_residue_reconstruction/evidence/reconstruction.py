"""Exact tests of phase-dependent dyadic reconstruction and its naive repair."""
from fractions import Fraction as F
from math import gcd
import json
from tools import Checker

CHECKER=Checker(quiet=True)


def require(condition,label):
    if not CHECKER.check(label,bool(condition)):
        raise ValueError(label)


def balanced(K,m):
    return [((i+1)*K)//m-(i*K)//m for i in range(m)]



def upper_power(x):
    q=1
    while q<=x:
        q*=2
    return q


def residue(x,q):
    require(x.denominator%2, 'odd denominator for dyadic reduction')
    return x.numerator*pow(x.denominator,-1,q)%q


def literal(word,dd):
    H=0
    for e in word:
        H=gcd(H,e-1)
    M=(1<<H)-1
    N,B=0,1
    for e in word:
        N=3*N+B*(((1<<(e-1))-1)//M)
        B<<=e
    D=B-3**len(word)
    require(D>0, 'positive complete closing denominator')
    u=F(dd*N,D)
    U=[]
    for e in word:
        U.append(u)
        u=(3*u+dd*((1<<(e-1))-1)//M)/(1<<e)
    require(u==U[0], 'full cyclic closing row')
    return H,U


def check(word,dd):
    H,U=literal(word,dd)
    M=(1<<H)-1
    naive=[(upper_power(u),residue(u,upper_power(u))) for u in U]
    enough=[]
    for u,e in zip(U,word):
        t=((1<<(e-1))-1)//M
        q=max(1<<e,upper_power(3*u+dd*t))
        enough.append((q,residue(u,q)))
    naive_ok=all(r<=u for u,(q,r) in zip(U,naive))
    ok=all(r<=u for u,(q,r) in zip(U,enough))
    ordinary=all(u.denominator==1 for u in U)
    require(ok==ordinary, 'adaptive floor criterion equals ordinary integrality')
    if ok:
        R=[r for q,r in enough]
        require(all(F(r)==u for r,u in zip(R,U)), 'integral representatives reconstruct the cycle')
    return dict(H=H,dd=dd,ordinary=ordinary,naive_ok=naive_ok,
                sufficient_ok=ok,min_U=float(min(U)),
                first_failure=next((i for i,(u,(q,r)) in enumerate(zip(U,enough)) if r>u),None))


def run():
    rows=[]
    H,U=literal((1,2,2),1)
    require(U==[F(14,5),F(21,5),F(17,5)], 'naive-threshold control values')
    r=check((1,2,2),1)
    require(r['naive_ok'] and not r['sufficient_ok'], 'naive threshold fails; outgoing threshold rejects')
    rows.append(r)
    for H,K,E,dd in [(2,17,27,1),(2,41,65,1),(2,147,233,1),
                     (2,253,401,1),(2,612,970,1),(3,41,65,5)]:
        if (E-K)%H:
            continue
        gs=balanced(K,(E-K)//H)
        word=tuple(e for g in gs for e in (1,)*(g-1)+(H+1,))
        rows.append(check(word,dd))
    for word,dd in [((1,1,3),5),((4,1,1,1,1),13),((1,1,1,4),47),
                    ((2,),1),((1,2,2),5),((1,3,1,1,1,3),59)]:
        rows.append(check(word,dd))
    print(json.dumps(rows,indent=2))
    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(run())
