"""Test the constant-discount repair from the unchanged paid original.

This deliberately drops J^16<=X^15 and the optional S0>1/fresh-triple rules.
It does not claim to be an AF path. Complete prices and terminal bodies remain.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
from arithmetic_checks import orbit, pair, need
from support_bank import N0, INIT, Cut

hs=orbit(N0,160)
A,B=INIT
q0=F(A*N0+B,A)
q=q0
t=71
edges=[]
while t<149:
    r,delta=(F(32,27),5) if q<F(9,8)*q0 else (F(8,9),3)
    qq=q*r
    tn=t+delta
    need(q0<=qq<F(4,3)*q0,'exact bounded-balancing interval')
    old=(q.denominator,q.numerator-N0*q.denominator)
    new=(qq.denominator,qq.numerator-N0*qq.denominator)
    z=pair(hs[t],old,new)
    need(z and z['paid'] and z['subquarter'],'complete body and constant price')
    need(Cut(hs[tn]).body(qq),'complete terminal transport')
    edges.append(dict(t=t, next_cut=tn, ratio=str(r),
                      J_over_X=str(z['J']/hs[t]['x']),
                      leading_in=z['a'],leading_out=z['c'],
                      fixed_power_saving=z['prototype']))
    q,t=qq,tn
out=dict(source=N0,initial=list(INIT),initial_payment=71,edges=edges,
         edge_count=len(edges),terminal=t,
         fixed_power_saving_edges=sum(e['fixed_power_saving'] for e in edges),
         caveat='Drops fixed power saving, genuine divisor consumption and triple freshness.')
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='edges'},indent=2))
