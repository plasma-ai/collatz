"""Stopped-time survival counts and the sign-conjugate control of Haar coupling."""
from .common import ASSETS, ROOT, need

from collections import Counter
from fractions import Fraction as F
from math import comb
import json

from .core import step



def general_step(e,c,b,B):
    a=(b+c)%2
    ep=e+a-b
    D=F(c,3**max(-e,0))
    Dp=(3**a*D+B*a-B*F(3)**ep*b)/2
    cp=Dp*3**max(-ep,0)
    need(cp.denominator==1,"signed decoder has integral carry")
    return ep,cp.numerator


def run():
    e,c=3,269
    for _ in range(4):
        e,c=step(e,c,1)
    need((e,c)==(1,140),"actual four-O prefix leaves nonzero exponent")
    states=Counter({(e,c):1})
    rows=[]
    for t in range(1,25):
        nxt=Counter()
        for (e,c),mass in states.items():
            for b in (0,1):
                ep,cp=step(e,c,b)
                if ep>0:
                    nxt[(ep,cp)]+=mass
        states=nxt
        if t%2==0:
            k=t//2
            surviving=sum(states.values())
            need(surviving>=comb(2*k,k),"physical survival dominates the embedded-walk ballot count")
            need(F(comb(2*k,k)**2,16**k)>=F(1,4*k),"elementary inverse-square-root lower bound")
            rows.append(dict(remaining_bits=t,surviving_prefixes=surviving,
                             denominator=1<<t,ballot_lower_numerator=comb(2*k,k),states=len(states)))
    for e in range(-8,9):
        for c in range(-100,101):
            for b in (0,1):
                ep,cp=step(e,c,b)
                need(general_step(e,-c,b,-1)==(ep,-cp),
                     "the entire decoder is conjugate to the 3x-1 control")
    data=dict(initial_postprefix_state=[1,140],survival=rows)
    return data
