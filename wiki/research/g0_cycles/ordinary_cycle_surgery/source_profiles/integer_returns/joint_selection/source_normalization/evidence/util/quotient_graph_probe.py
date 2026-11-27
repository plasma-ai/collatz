"""Exact exploratory quotient-seed near transitions; no ordinary existence claim."""
from __future__ import annotations
import json
import math
from pathlib import Path
from fractions import Fraction

HERE = Path(__file__).resolve().parents[1] / "assets"
OUTPUT = HERE.parent / "output"
OUTPUT.mkdir(exist_ok=True)
ASSETS = HERE
GUARDS = HERE / "position_guards.json"

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def rho(w):
    n,a=0,0
    for e in w:
        n=3*n+(1<<a)
        a+=e
    return n

def source(w):
    K,A=len(w),sum(w)
    D=(1<<A)-3**K
    require(D>0, 'positive determinant')
    r=rho(w); g=math.gcd(r,D); c=D//g
    x=r//g; xs=[]
    for e in w:
        xs.append(x)
        z=3*x+c
        require(z%(1<<e)==0 and (z>>e)%2==1, 'literal source')
        x=z>>e
    require(x==xs[0], 'source closes')
    return c,xs,D

def normalized(w,c,xs):
    cuts=[i for i,e in enumerate(w) if e==1]
    ts=[(cuts[(j+1)%len(cuts)]-i-1)%len(w) for j,i in enumerate(cuts)]
    us=[]
    for j,i in enumerate(cuts):
        scale=2*3**ts[j-1]
        require((xs[i]-c)%scale==0,'paid quotient')
        us.append((xs[i]-c)//scale)
    for j,u in enumerate(us):
        require(u>0 and u%2==1 and u%3==(-c)%3,'quotient domain')
        require((1<<(2*ts[j]+1))*us[(j+1)%len(us)]==3**(ts[j-1]+1)*u+c,'quotient recurrence')
    return cuts,ts,us
