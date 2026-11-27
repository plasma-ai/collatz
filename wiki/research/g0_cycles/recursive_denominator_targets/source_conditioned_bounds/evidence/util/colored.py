"""First tests for a parity-separated midpoint on complete binary sources."""
from bisect import bisect_left
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import json
import sys

HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE / "output"

from near_return import source,ROOT
from audit import need,step


def test(w):
    w,d,g,c,xs=source(w)
    ones=[i for i,e in enumerate(w) if e==1]
    twos=sorted((x,i) for i,x in enumerate(xs) if w[i]==2)
    vals=[z[0] for z in twos]
    if not ones or not twos:
        return None
    best=None
    for i,x in enumerate(xs):
        for j in ones:
            z=2*x-xs[j]
            p=bisect_left(vals,z)
            for t in (p-1,p):
                if t<0 or t>=len(twos):continue
                v,k=twos[t];err=z-v
                need(err%4==2,'parity nonvanishing')
                rec=(abs(err),i,j,k,err)
                if best is None or rec<best:best=rec
    mag,i,j,k,err=best
    return dict(word=w,K=len(w),A=sum(w),c=c,G=g,
                source_min=min(xs),passed=mag<2*c,indices=[i,j,k],error=err,
                error_over_c=str(Fraction(err,c)),
                seed=2*xs[i]-xs[j],phase=xs[k],
                seed_positive=2*xs[i]-xs[j]>c)


def divided(w):
    w,d,g,c,xs=source(w)
    classes=[]
    for one in (False,True):
        row=sorted((x,i) for i,x in enumerate(xs) if (w[i]==1)==one)
        classes.append(([z[0] for z in row],row))
    best=None
    for i,u in enumerate(xs):
        for j,v in enumerate(xs):
            delta=2*u-v-c
            if delta<=0:continue
            for h in range((delta & -delta).bit_length()-1):
                z=c+delta//2**h
                if 2*z<min(xs):continue
                _,e=step(z,c)
                vals,row=classes[int(e!=1)]
                p=bisect_left(vals,z)
                for t in (p-1,p):
                    if t<0 or t>=len(row):continue
                    x,k=row[t];err=z-x
                    need(err%4==2,'opposite colors enforce nonvanishing')
                    rec=(abs(err),i,j,k,h,err,e,z)
                    if best is None or rec<best:best=rec
    if best is None:return None
    mag,i,j,k,h,err,e,z=best
    return dict(word=w,K=len(w),A=sum(w),c=c,G=g,source_min=min(xs),
                passed=mag<2*c,indices=[i,j,k],height=h,
                error=err,error_over_c=str(Fraction(err,c)),seed=z,phase=xs[k],
                seed_e=e,phase_e=w[k],
                seed_over_min=str(Fraction(z,min(xs))))


def main(mode):
    if mode.startswith('retained'):
        p=ROOT/'wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json'
        fun=divided if mode.endswith('_divided') else test
        ans=[fun(row['source']) for cell in json.loads(p.read_text()) for row in cell['classes']]
    elif mode.startswith('stress'):
        p=ROOT/'wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json'
        fun=divided if mode.endswith('_divided') else test
        ans=[fun(list(map(int,json.loads(p.read_text())['word']))),
             fun([int(s) for s in '11112121222222122']),
             fun([int(s) for s in '112111121212222222222']),
             fun([int(s) for s in '11222']),
             fun([int(s) for s in '111111324'])]
    elif mode=='small':
        ans=[]
        for k in range(2,19):
            for b in range(1,k):
                a=k+b
                if 2**a<=3**k:continue
                for places in combinations(range(k),b):
                    w=[1]*k
                    for j in places:w[j]=2
                    if any(w>w[j:]+w[:j] for j in range(1,k)):continue
                    r=test(w)
                    if not r['passed']:
                        ans.append(r)
                        print('FIRST FAILURE',json.dumps(r),flush=True)
                        return ans
            print('completed',k,flush=True)
    else:raise ValueError(mode)
    return ans
