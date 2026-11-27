"""Paid binary one-cut quotients, with the native forcing retained."""
from pathlib import Path
from fractions import Fraction
import json
import sys
HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE / "output"

from near_return import source,prefix,ROOT
from audit import need


def test(w):
    w,d,g,c,xs=source(w)
    need(max(w)<=2,'binary source')
    cuts=[i for i,e in enumerate(w) if e==1]
    need(bool(cuts),'excluded all-two boundary')
    ts=[(cuts[(j+1)%len(cuts)]-i-1)%len(w) for j,i in enumerate(cuts)]
    us=[]
    for j,i in enumerate(cuts):
        q=(xs[i]-c)//2
        need(q>0 and q%2==1,'one-cut positive odd q')
        scale=3**ts[j-1]
        need(q%scale==0,'whole source pays 3-adic quotient')
        u=q//scale
        need(u%2==1 and (u+c)%3==0,'odd quotient in native residue class')
        us.append(u)
    for j,u in enumerate(us):
        need(2**(2*ts[j]+1)*us[(j+1)%len(us)]==3**(ts[j-1]+1)*u+c,
             'complete source quotient rows')
    E=sum(w)-len(w)
    near=None
    for j,u in enumerate(us):
        h=prefix(u,c,E,0)
        if h is not None:
            near=dict(cut=cuts[j],t_previous=ts[j-1],hit=h)
            break
    return dict(word=w,K=len(w),A=sum(w),c=c,G=g,source_min=min(xs),
                cuts=cuts,t=ts,u=us,minimum_u_over_c=str(Fraction(min(us),c)),
                residue_exclusion=min(us)<5*c,near=near)
