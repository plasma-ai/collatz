from fractions import Fraction
from pathlib import Path
import sys

from monotone import balanced, normalize, odometer, numerators

def orbit(t, eps, a=3):
    z=[t]
    for e in eps:
        z.append((a*z[-1]+(1<<e)-1)>>e)
    return z

def top(eps,a=3):
    K,E=len(eps),sum(eps); D=(1<<E)-a**K
    n=0; T=0
    for e in eps:
        n=a*n+((1<<e)-1)*(1<<T); T+=e
    return n//D

def gfp(eps,a=3):
    t=top(eps,a)
    while True:
        z=orbit(t,eps,a)
        if z[-1]==t:return z[:-1]
        assert z[-1]<t
        t=z[-1]

def forcing(z,eps,a=3):
    return [(1<<e)*z[(i+1)%len(z)]-a*z[i] for i,e in enumerate(eps)]
