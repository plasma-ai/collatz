"""Complete union-language first test for arbitrary positive filters.

No coefficient or support bound is imposed. Unions are only a necessary
condition; every reported candidate still needs its exact filter.
"""
import json
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
from .core import masks, numerators, rotation, need



def unions_for(e,h):
    n=len(e)
    f0=[a+h[(i+1)%n]-h[i] for i,a in enumerate(e)]
    bad={i for i,a in enumerate(f0) if a<2}
    target_ones=2*n-sum(e)
    shifted=[sum(1<<((i-s)%n) for i in bad) for s in range(n)]
    seen={shifted[0]}
    todo=list(seen)
    final=set()
    while todo:
        u=todo.pop()
        if u.bit_count()==target_ones:
            final.add(u)
        for v in shifted:
            w=u|v
            if w not in seen and w.bit_count()<=target_ones:
                seen.add(w)
                todo.append(w)
    return len(seen),final


def scan(e):
    e=tuple(e)
    ns,D=numerators(e)
    G=gcd(D,ns[0])
    source_max=max(ns)
    source_min=min(ns)
    report=[]
    targets=set()
    for h in masks(e):
        visits,uu=unions_for(e,h)
        hits=[]
        for u in sorted(uu):
            f=tuple(1 if u>>i&1 else 2 for i in range(len(e)))
            nr,Dt=numerators(f)
            need(Dt==D,'union count preserved')
            if nr[0]%G:
                continue
            is_rot=rotation(e,f)
            strict_max=max(nr)<source_max
            strict_min=min(nr)<source_min
            hits.append(dict(word=f,rotation=is_rot,strict_maximum=strict_max,strict_minimum=strict_min))
            if not is_rot:
                targets.add(f)
        report.append(dict(mask=h,visited=visits,unions=len(uu),admitted=hits))
    return dict(word=e,Delta=D,G=G,mask_count=len(report),
                visited=sum(r['visited'] for r in report),unions=sum(r['unions'] for r in report),
                nonrotation_targets=len(targets),masks=report)
