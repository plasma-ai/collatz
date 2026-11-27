"""Exact finite minimum bound and strong-induction stopping check for K<8192.

The full default checks every odd positive start up to the derived bound.
No finite orbit cutoff is treated as success. Integer arithmetic is exact.
"""
import argparse
import json
from pathlib import Path

from core import need

HERE = Path(__file__).resolve().parent.parent


def bounds():
    p=1;maximum=0;at=None
    for k in range(1,8192):
        p*=3
        a=p.bit_length()
        q=1<<a;d=q-p
        need(d>0 and (q>>1)<p,'least positive determinant')
        # min x < k*2^a/(3*(2^a-3^k)); ceil(B)-1 is the exact
        # largest integer compatible with this strict upper bound.
        b=(k*q-1)//(3*d)
        if b>maximum:maximum=b;at=(k,a)
    return maximum,at


def run():
    limit,at=bounds()
    print('Exact maximum minimum bound',limit,'at',at,flush=True)
    rows=0;peak=1;longest=0;worst=1;tested=0
    for n in range(3,limit+1,2):
        x=n;steps=0
        while x>=n:
            x=3*x+1
            a=(x&-x).bit_length()-1
            x >>= a
            steps+=1
            peak=max(peak,x)
            # This is a failure cap, never an acceptance condition.
            need(steps<100000,'unresolved ordinary stopping path')
        need(0<x<n and x%2==1,'strict earlier odd landing')
        tested+=1;rows+=steps
        if steps>longest:longest=steps;worst=n
    result=dict(period_max=8191,minimum_bound=limit,bound_attained_at=at,
                odd_starts_checked=tested,odd_steps=rows,largest_odd_seen=peak,
                longest_prefix=longest,longest_start=worst)
    return result
