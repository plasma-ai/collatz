"""Exact arithmetic screen for finite branching of paid source schedules.

Every original's expiry bound is finite in native three. This verifies the
bound on retained paths; arbitrary-depth existence is deliberately not tested
or inferred from these finite paths.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

from arithmetic_checks import core, local, need, orbit, v2

OUT = Path(__file__).resolve().parents[1] / 'assets'


def first_forbidden(n,q):
    e=v2(q.numerator)-v2(q.denominator)
    V=core(q.denominator)
    left=V*V*2**max(-2*e,0)
    right=(n+1)**3*2**max(2*e,0)
    t=0
    while left<=right:
        left*=32
        right*=27
        t+=1
    return t,e,V


def screen(tag):
    data=json.loads((OUT/f'{tag}.json').read_text())
    n=data['source']; hs=orbit(n,149)
    records=[]
    for row in data['originals']:
        A,B=row
        q=F(A*n+B,A)
        stop,e,V=first_forbidden(n,q)
        paid=[]
        for z in hs:
            a,b=local(z,row)
            need(a>=V*F(2)**(z['t']-e),'native denominator lower bound')
            need(z['x']+1<=F(3,2)**z['t']*(n+1),'positive-three growth bound')
            if a*a<=z['x']**3:
                need(z['t']<stop,'paid cut strictly before exact expiry bound')
                paid.append(z['t'])
        records.append(dict(e=e,V=V,first_forbidden_by_bound=stop,
                            checked_paid_cuts=len(paid),last_checked_paid_cut=max(paid) if paid else None))
    cut_counts=[]
    for t in data['cuts']:
        X=hs[t]['x']; cap=isqrt(X**3)
        # With local leading a<=cap and 0<N/a<=2X, there are at most
        # sum_{a=1}^cap 2aX = X cap(cap+1) local rows, before primitivity.
        cut_counts.append(dict(t=t,leading_cap=cap,local_row_count_upper=X*cap*(cap+1)))
    return dict(tag=tag,expiry_bounds=records,finite_local_banks=cut_counts)
