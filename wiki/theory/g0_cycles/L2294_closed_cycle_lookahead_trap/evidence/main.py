"""Replay the explicit closed-cycle lookahead obstruction in L2294.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2294_closed_cycle_lookahead_trap/evidence/main.py
Reconstructs W1, checks seven disjoint primitive zero blocks, the padded
unit-valued vector and all numerical inequalities used in the universal
one/two-step bound. Also checks 324 illustrative two-step paths; they
are not an enumeration of the universal family. Reads the L2289 word
and shared circuit helper, writes no files; standard library, under a
second and 512 MiB. The quantifier is proved by the retained bound.
"""
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json
import sys

from tools import Checker

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
sys.path.insert(0,str(ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/evidence'))
from util import circuits  # noqa: E402

CHECKER=Checker(quiet=True)
BLOCKS=(
    ((4,5,6,7),(-6,11,7,-12)),
    ((8,9,10,11),(9,-9,-8,8)),
    ((13,14,15,16),(9,-9,-8,8)),
    ((19,20,21,22),(-6,11,7,-12)),
    ((23,24,25,26),(9,-27,14,4)),
    ((32,33,34,35),(9,-9,-8,8)),
    ((36,37,38,39),(-6,11,7,-12)),
)


def need(ok,message):
    CHECKER.check(message,ok)
    if not ok:
        raise ArithmeticError(message)


def value(C,un):
    return sum(v*un[i] for i,v in C.items())


def canonical(T,ls,un):
    i,j,k=sorted(T,key=un.__getitem__)
    c=(ls[j]-ls[k],ls[k]-ls[i],ls[i]-ls[j])
    g=gcd(*c)
    if not g:
        c,g=(1,-2,1),1
    return dict(zip((i,j,k),(v//g for v in c)))


def mixed(C,R,p,q):
    raw={i:p*C.get(i,0)+q*R.get(i,0) for i in C.keys()|R.keys()}
    g=gcd(*raw.values())
    if not g:
        raise ArithmeticError('zero coefficient vector')
    return {i:v//g for i,v in raw.items() if v},g


def main():
    asset=ROOT/'wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/assets/refuting_words.json'
    runs=json.loads(asset.read_text())['W1']
    w=[a for a,r in runs for _ in range(r)]
    xs,us,ts=circuits.cycle(w)
    d=lcm(*(x.denominator for x in xs))
    ls=[1 << t for t in ts]
    un=[int(u*d) for u in us]
    need(len(w)==306 and sum(w)==485 and min(xs)>1 and gcd(d,6)==1,
         'literal primitive positive comparison cycle')
    base={1:3,2:1,3:-4}
    u0=value(base,un)
    need(w[1:3]==[1,2] and ts[1:4]==[126,126,126] and u0==-(1 << 127)*d,
         'literal base vector has the specified two-prime-unit value')
    zeros=[]
    for ids,coeff in BLOCKS:
        C=dict(zip(ids,coeff))
        need(gcd(*coeff)==1 and sum(coeff)==0 and sum(v*ls[i] for i,v in C.items())==0
             and value(C,un)==0,'specified primitive zero-value kernel vector')
        zeros.append(C)
    need(len(set(base).union(*(set(C) for C in zeros)))==31,
         'seven four-coordinate blocks are disjoint from each other and the base')
    L=max(2,max(ls))
    V=3*L*max(un)
    B=18*V
    m=B.bit_length()+1
    a=6**m
    need(B.bit_length()==746 and m==747,'specified exponent from the universal size bound')
    need((1 << m)>B and 3**m>B and a*abs(u0)>B*(d+1),
         'uniform two-valuation and real-domination inequalities')
    C={i:a*v for i,v in base.items()}
    for Z in zeros:
        C.update(Z)
    need(gcd(*C.values())==1 and sum(C.values())==0
         and sum(v*ls[i] for i,v in C.items())==0 and value(C,un)==a*u0,
         'padded vector is primitive and in both kernels with the exact unit value')
    need(circuits.strip23(value(C,un))==d,'initial norm is exactly one')
    # These triangles touch six distinct blocks; a seventh is untouched.
    R=canonical((4,8,13),ls,un)
    S=canonical((19,23,32),ls,un)
    count=0
    for p,q,r,s in product((1,2,3),(-3,-2,-1,1,2,3),(1,2,3),(-3,-2,-1,1,2,3)):
        D,g1=mixed(C,R,p,q)
        E,g2=mixed(D,S,r,s)
        offset=r*q*value(R,un)+g1*s*value(S,un)
        need(circuits.strip23(g1)==circuits.strip23(g2)==1 and g1<=3 and g1*g2<=9,
             'illustrative path has bounded two-prime-unit normalizers')
        need(g1*g2*value(E,un)==r*p*a*u0+offset and abs(offset)<=B,
             'illustrative path obeys the exact universally bounded offset formula')
        need(value(E,un) and circuits.strip23(value(E,un))>=d,
             'illustrative path cannot give a strict certificate')
        count+=1
    D,g1=mixed(C,R,1,1)
    E,g2=mixed(D,R,1,-1)
    need(E==C and g1==g2==1,'zero-offset return is an exact plateau')
    escape={0:3,1:-7,2:-2,5:6}
    need(0<5*circuits.strip23(value(escape,un))<3*d,
         'the closed cycle still has its strict four-point certificate elsewhere')
    print(f'Seven zero blocks; exponent {m}; norm one; universal bound inequalities passed.')
    print(f'{count} illustrative two-step paths and the zero-offset plateau passed.')
    return CHECKER.finish()+circuits.CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
