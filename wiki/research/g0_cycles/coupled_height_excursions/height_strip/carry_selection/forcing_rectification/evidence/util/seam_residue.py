"""Pressure the seam formula with ordinary unit finite paths, not rational seeds."""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from util.denominator_controls import numerator, seam_test
from util.sum_cycle_control import construct, need, v2

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def path(x, t, multiplier=3, forcing=1):
    xs, w = [x], []
    for _ in range(t):
        z = multiplier*x+forcing
        e = v2(z)
        x = z >> e
        xs.append(x); w.append(e)
    return xs, w


def unit_pair(t, x, y):
    xx,u = path(x,t); yy,v = path(y,t)
    need(min(xx+yy)>1, 'ordinary positive finite unit paths avoiding one')
    E,Fv=sum(u),sum(v)
    need(E>Fv and (E-Fv)%2==0, 'opposite integral half heights')
    a,H=(E+Fv)//2,(E-Fv)//2
    L=1 << H; c=3**t; D=(1 << a)-c; M=(1 << a)+c
    need(t%2==1 and D>0 and a<2*t, 'odd-half nontrivial unit domain')
    S=x+L*y
    need(S==L*xx[-1]+yy[-1], 'returned ordinary unit sum')
    w=u+v; r=numerator(w); den=D*M; d=den//gcd(den,r)
    X0=d*r//den
    # The words here need not be primitive; obtain the 2t presentation directly.
    native=[X0]; z=X0
    for e in w:
        z0=3*z+d; need(v2(z0)==e,'native source valuation')
        z=z0 >> e; native.append(z)
    need(z==X0 and M%d==0, 'one closed D-full rational exchanged source')
    native=native[:-1]
    u0=native[0]-L*native[t]; B=1 << (a+H+1)
    z=F(d*x-native[0],B)
    need(z.denominator==1, 'exact source-denominator integer lift')
    z=int(z)
    need(x-yy[-1] == 2*L*(M//d)*z, 'strong seam quantum')
    left,right=sorted((F(-u0,2*B),F(u0,4*c*L)))
    reverses=(x-L*y)*(L*xx[-1]-yy[-1])<0
    need(reverses==(left<z<right), 'exact reversal interval')
    return dict(t=t,a=a,H=H,x=xx,y=yy,u=u,v=v,S=S,d=d,gM=M//d,
                native_X0=native[0],native_Y0=native[t],native_U0=u0,
                z=z,z_residue=z%d,interval=[str(left),str(right)],
                small_defect_bound=abs(u0)<=4*c*L,
                bound_ratio=str(F(abs(u0),4*c*L)),
                delta=x-yy[-1],k=x-L*xx[-1],reverses=reverses,
                ratio=str(F(abs(x-L*xx[-1]),abs(x-yy[-1]))))


def check_seam_residue():
    # Existing exact finite witnesses; no expanded search or census is used.
    seeds=[(5,43,27),(5,19,27),(5,51,27),(5,67,27),
           (5,65,31),(5,65,41),(5,49,31),(5,49,41),(17,459,243)]
    rows=[unit_pair(*s) for s in seeds]
    need(all(not r['reverses'] for r in rows), 'retained witness standings')
    seed=json.loads((ASSETS/'sum_cycle.json').read_text())
    large=construct(seed['S'],seed['H'],seed['alpha'],cut=seed['chosen_cut'])
    d=int(large['d']); w=large['word']; native=[int(large['X0'])]
    for e in w:
        z=3*native[-1]+d
        need(v2(z)==e,'large source valuation replay')
        native.append(z >> e)
    need(native[-1]==native[0],'large source closure replay')
    native=native[:-1]
    cuts=[seam_test(d,native,w,i) for i in range(large['t'])]
    summary=dict(t=large['t'],a=large['a'],cuts=len(cuts),
                 outside_small_bound=sum(not r['small_defect_exclusion'] for r in cuts),
                 reversing=sum(len(r['reversals']) for r in cuts))
    need(summary==dict(t=559,a=886,cuts=559,outside_small_bound=0,reversing=0),
         'every large-source oriented cut lies in the conditional exclusion')
    need(rows[-1]['native_U0']==-1741953937 and rows[-1]['d']==263357891
         and rows[-1]['z']==-5 and not rows[-1]['small_defect_bound'],
         'ordinary finite witness lies outside the conditional bound')
    out=dict(unit_finite_pairs=rows,large_source=summary)
    (HERE/'seam_residue.json').write_text(json.dumps(out,indent=2)+'\n')
    for r in rows:
        print({k:r[k] for k in ['t','a','H','d','gM','z','interval','bound_ratio','ratio']})
    print('large',summary)
