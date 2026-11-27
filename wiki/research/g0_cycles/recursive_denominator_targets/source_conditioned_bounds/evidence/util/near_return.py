"""Changed-clock first tests on complete sources, with exact endpoint errors.

The tested sufficient condition is a source-paid positive odd seed and an
actual prefix with 0<E'<E, D'>0, all states>c, and |end-start|<2c.
At actual c=1 the even endpoint error must vanish. No uniform supplier is
claimed. A stronger optional floor keeps every state at least half the
source minimum and removes near-base artifacts on high-minimum controls.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd
import json
import sys
HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE / "output"

from audit import numer, need, step, period, phases



def source(w):
    w = list(w[:period(list(w))])
    d = 2**sum(w)-3**len(w)
    g = gcd(numer(w),d)
    c = d//g
    xs = phases(w,c)
    return w,d,g,c,xs


def prefix(z,c,E,floor):
    if z <= c or 2*z < floor:
        return None
    x,a,word,states = z,0,[],[z]
    for k in range(1,2*E):
        x,e = step(x,c)
        a += e
        word.append(e)
        states.append(x)
        if x <= c or 2*x < floor or a-k >= E:
            break
        if 0<a-k<E and 2**a>3**k and abs(x-z)<2*c:
            need(2**a*(x-z)==c*numer(word)-(2**a-3**k)*z,'full endpoint identity')
            return dict(seed=z,word=word,states=states,E=a-k,b=sum(e>1 for e in word),
                        minimum=min(states),error=x-z,error_over_c=str(Fraction(x-z,c)))
    return None


def search(w,floor_on=False):
    w,d,g,c,xs=source(w)
    E=sum(w)-len(w)
    ds=[x-c for x in xs]
    floor=min(xs) if floor_on else 0
    seen=set()
    attempts=0
    def test(z,plus,minus,h):
        nonlocal attempts
        if z in seen:return None
        seen.add(z);attempts+=1
        h1=prefix(z,c,E,floor)
        if h1:
            h1.update(plus=plus,minus=minus,height=h)
        return h1
    for radius in (1,2,3):
        for np in range(radius+1):
            for plus in combinations_with_replacement(range(len(w)),np):
                u=sum(ds[i] for i in plus)
                for minus in combinations_with_replacement(range(len(w)),radius-np):
                    delta=u-sum(ds[i] for i in minus)
                    if delta==0:continue
                    v=(delta & -delta).bit_length()-1
                    for h in range(v):
                        z=c+delta//2**h
                        if z<=c or 2*z<floor:continue
                        hit=test(z,plus,minus,h)
                        if hit:
                            return dict(source=w,K=len(w),A=sum(w),G=g,c=c,
                                        source_min=min(xs),attempts=attempts,hit=hit)
    return dict(source=w,K=len(w),A=sum(w),G=g,c=c,source_min=min(xs),attempts=attempts,hit=None)


def run_retained(floor):
    path=ROOT/'wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json'
    cells=json.loads(path.read_text())
    rows=[]
    for cell in cells:
        for row in cell['classes']:
            r=search(row['source'],floor)
            need((2**cell['A']-3**cell['K'])//row['g']==r['c'],
                 'primitive reduction preserves original forcing')
            r.update(presented_K=cell['K'],presented_A=cell['A'],presented_G=row['g'])
            rows.append(r)
            if r['hit'] is None:
                print('FIRST FAILURE',json.dumps(r),flush=True)
                return rows
    return rows


def long_test():
    p=ROOT/'wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json'
    w=list(map(int,json.loads(p.read_text())['word']))
    w,d,g,c,xs=source(w)
    z=2*xs[31]-xs[19]
    hit=prefix(z,c,sum(w)-len(w),0)
    need(hit is not None,'fixed witness at its stated floor')
    return dict(K=len(w),A=sum(w),G=g,c=c,source_min=min(xs),
                seed_over_c=str(Fraction(z,c)),hit=hit,
                half_minimum_floor=prefix(z,c,sum(w)-len(w),min(xs)) is not None)


def long_floor():
    p=ROOT/'wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json'
    w=list(map(int,json.loads(p.read_text())['word']))
    w,d,g,c,xs=source(w)
    attempts=0
    for i,u in enumerate(xs):
        for j,v in enumerate(xs):
            if i==j:continue
            z=2*u-v
            if 2*z<min(xs):continue
            attempts+=1
            hit=prefix(z,c,sum(w)-len(w),min(xs))
            if hit:
                hit.update(plus=[i,i],minus=[j],height=0)
                return dict(K=len(w),A=sum(w),G=g,c=c,source_min=min(xs),attempts=attempts,hit=hit)
    return dict(K=len(w),A=sum(w),G=g,c=c,source_min=min(xs),attempts=attempts,hit=None)
