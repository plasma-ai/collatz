"""Replay the complete short-canonical-addition traps in L2292.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2292_short_circuit_descent_traps/evidence/main.py
Reads the L2289 exponent asset and the shared exact circuit helper. No
scratch output is an input; writes no files. Exact standard-library
arithmetic, about half a minute and 512 MiB. Checks literal cycles,
the unique global canonical minimum of W2, every stated neighborhood,
the surviving strict certificates, subset ideal and zero, and controls.
This is finite author evidence, not a uniform cycle exclusion.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json
import sys

from tools import Checker

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/evidence'))
from util import circuits  # noqa: E402

CHECKER = Checker(quiet=True)
MULTIPLIERS = [(p,q) for p,q in product(range(1,4),range(-3,4))
               if q and gcd(p,q)==1]


def need(ok, message):
    CHECKER.check(message, ok)
    if not ok:
        raise ArithmeticError(message)


def dataset(w, q=3, offset=1):
    xs,us,ts=circuits.cycle(w,q,offset)
    d=lcm(*(x.denominator for x in xs))
    ls=[1 << t for t in ts]
    un=[int(x*d) for x in us]
    return xs,d,ls,un


def canonical(T, ls, un):
    i,j,k=sorted(T,key=un.__getitem__)
    c=(ls[j]-ls[k],ls[k]-ls[i],ls[i]-ls[j])
    g=gcd(*c)
    if not g:
        c,g=(1,-2,1),1
    return dict(zip((i,j,k),(v//g for v in c)))


def mixed(P,Q,p,q):
    ids=sorted(P.keys() | Q.keys())
    c=[p*P.get(i,0)+q*Q.get(i,0) for i in ids]
    g=gcd(*c)
    return {} if not g else {i:v//g for i,v in zip(ids,c) if v}


def value(C, un):
    return sum(v*un[i] for i,v in C.items())


def orient(C):
    ids=sorted(C)
    sign=1 if C[ids[0]]>0 else -1
    return tuple((i,sign*C[i]) for i in ids)


def kernel(C,ls):
    return (C and gcd(*C.values())==1 and sum(C.values())==0
            and sum(v*ls[i] for i,v in C.items())==0)


def neighborhood(C,ls,un):
    support=set(C)
    triples={tuple(sorted((*ij,k))) for ij in combinations(support,2)
             for k in range(len(un)) if k not in ij}
    best=least_canonical=None
    minimizers=set()
    zeros=count=0
    for T in sorted(triples):
        R=canonical(T,ls,un)
        s=circuits.strip23(value(R,un))
        least_canonical=s if least_canonical is None else min(least_canonical,s)
        for p,q in MULTIPLIERS:
            out=mixed(C,R,p,q)
            if not out:
                continue
            count+=1
            z=value(out,un)
            if not z:
                zeros+=1
                continue
            s=circuits.strip23(z)
            if best is None or s<best:
                best,minimizers=s,set()
            if s==best:
                minimizers.add(orient(out))
    return best,minimizers,(len(triples),count,zeros),least_canonical


def global_minimum(ls,un):
    best=None
    minimizers=[]
    zeros=count=0
    for T in combinations(range(len(un)),3):
        z=value(canonical(T,ls,un),un)
        if not z:
            zeros+=1
            continue
        count+=1
        s=circuits.strip23(z)
        if best is None or s<best:
            best,minimizers=s,[T]
        elif s==best:
            minimizers.append(T)
    return best,minimizers,count,zeros


def check_main(words):
    prepared={}
    for name in ('W1','W2'):
        w=[a for a,r in words[name] for _ in range(r)]
        xs,d,ls,un=dataset(w)
        need(len(w)==306 and sum(w)==485 and min(xs)>1, name+': literal comparison domain')
        need(d>1 and gcd(d,6)==1,name+': reduced denominator prime to six')
        prepared[name]=(w,xs,d,ls,un)

    w,xs,d,ls,un=prepared['W2']
    best,mins,count,zeros=global_minimum(ls,un)
    C0={1:-1,7:9,12:-8}
    C1={1:-3,7:29,12:-54,16:28}
    C2={1:-3,7:29,9:1,12:-61,16:34}
    need(mins==[(1,7,12)] and count==4728720 and zeros==0,
         'W2: unique minimum among all nonzero canonical triples')
    need(orient(C0)==orient(canonical((1,7,12),ls,un)),'specified minimum triangle')
    scores=[circuits.strip23(value(C,un)) for C in (C0,C1,C2)]
    need(all(kernel(C,ls) for C in (C0,C1,C2)),'three primitive kernel vectors')
    need(best==scores[0]>scores[1]>scores[2]>d and 100*scores[2]<103*d,
         'strict descent remains above one')
    for C,expected,counts in ((C0,C1,(910,12739,0)),
                              (C1,C2,(1816,25424,0)),
                              (C2,C1,(3020,42280,0))):
        least,mins,actual,canon=neighborhood(C,ls,un)
        need(actual==counts,'specified complete mixed-neighborhood counts')
        need(least==circuits.strip23(value(expected,un)) and mins=={orient(expected)},
             'unique specified steepest neighbor up to sign')
        need(canon>=best>d,'canonical-only moves do not certify')
    need(orient(mixed(C0,canonical((12,7,16),ls,un),3,-2))==orient(C1),
         'first explicit permitted move')
    need(orient(mixed(C1,canonical((12,9,16),ls,un),1,-1))==orient(C2),
         'second explicit permitted move')
    D={1:3,7:-29,9:4,12:40,16:-34,25:16}
    E={1:9,7:-94,9:27,12:120,16:-110,25:48}
    need(kernel(D,ls) and kernel(E,ls),'primitive six-point escape vectors')
    need(orient(mixed(C2,canonical((12,9,25),ls,un),1,1))==orient(D),
         'permitted uphill escape step')
    need(orient(mixed(D,canonical((7,9,16),ls,un),3,-1))==orient(E),
         'permitted second escape step')
    dscore=circuits.strip23(value(D,un))
    escore=circuits.strip23(value(E,un))
    need(dscore>scores[2] and 0<50*escore<3*d,'exact uphill escape to a norm below 3/50')

    P,Q={0:-1,1:1},{2:-1,4:1}
    A,B=value(P,un),value(Q,un)
    need(ls[0]==ls[1]==2*ls[2]==2*ls[4], 'subset has two repeated heights')
    need(circuits.strip23(gcd(A,B))==1,'subset unrestricted ideal has minimum norm 1/d')
    dirs=[(0,1)]+[(p,q) for p in range(1,4) for q in range(-3,4) if gcd(p,q)==1]
    need(len(dirs)==16 and all(value(mixed(P,Q,p,q),un) and
         circuits.strip23(value(mixed(P,Q,p,q),un))>27*d for p,q in dirs),
         'all sixteen bounded directions in this actual-cycle subset fail')
    C={0:3,1:-11,2:24,3:-16}
    need(ls[:4]==[1 << t for t in (125,125,124,123)],'specified zero-vector literal heights')
    need(kernel(C,ls) and value(C,un)==0,'genuine primitive annular-kernel zero')
    rho=Fraction(3,2)
    need(all(xs[j]+1==rho**j*(xs[0]+1) for j in range(4)),'literal constant-one block')
    need(value(C,un)==sum(Fraction(v*ls[i])*rho**i for i,v in C.items())*(xs[0]+1)*d,
         'block factorization, including its exact zero')

    w,xs,d,ls,un=prepared['W1']
    C={1:3,2:1,3:-4}
    need(w[1:3]==[1,2] and ls[1]==ls[2]==ls[3]==1 << 126,'unit trap rows and heights')
    need(kernel(C,ls) and value(C,un)==-(1 << 127)*d,'unit trap exact value')
    least,mins,counts,canon=neighborhood(C,ls,un)
    need(counts==(910,12740,0) and least>2*d and canon>d,'complete unit trap, without plateaus')
    tris=[canonical(T,ls,un) for T in combinations((0,1,2,3),3)]
    need(any(mixed(P,Q,p,q) and orient(mixed(P,Q,p,q))==orient(C)
             for P,Q in combinations(tris,2) for p,q in MULTIPLIERS),
         'unit trap is already a short two-circuit combination')

    for name,C,bound in (('W1',{0:3,1:-7,2:-2,5:6},Fraction(3,5)),
                          ('W2',{0:-14,4:31,1:-1,10:-16},Fraction(1))):
        _,_,d,ls,un=prepared[name]
        z=value(C,un)
        need(kernel(C,ls) and z and Fraction(circuits.strip23(z),d)<bound,
             name+': global four-point success survives the local trap')
    print('W2: all 4728720 canonical triples and the 12739, 25424, 42280 mixed presentations passed.')
    print('W1: all 12740 mixed presentations at the unit trap passed.')


def controls():
    for q,offset,expected in ((3,-1,[5,7]),(3,-1,[17,25,37,55,41,61,91]),
                              (5,1,[13,33,83]),(5,1,[17,43,27])):
        w=[((q*x+offset)&-(q*x+offset)).bit_length()-1 for x in expected]
        xs,d,ls,un=dataset(w,q,offset)
        need(xs==expected and d==1,'specified literal integer control retained')
        tris=[canonical(T,ls,un) for T in combinations(range(len(xs)),3)]
        valid=True
        for P,Q in combinations(tris,2):
            for p,r in MULTIPLIERS:
                C=mixed(P,Q,p,r)
                z=value(C,un)
                valid=valid and (not z or circuits.strip23(z)>=1)
        need(valid,'no short integer control combination is a strict certificate')


def main():
    need(len(MULTIPLIERS)==14,'complete primitive multiplier list up to sign')
    asset=ROOT/'wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/assets/refuting_words.json'
    check_main(json.loads(asset.read_text()))
    controls()
    return CHECKER.finish()+circuits.CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
