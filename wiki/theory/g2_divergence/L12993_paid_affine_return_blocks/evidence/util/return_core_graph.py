"""Necessary core graph for all native-scaled observed return centers.

Includes every possible native scaling through the complete tuple superset.
If a core edge is absent, no choice of scaling or cut can realize it in the
stated finite range. A present edge is only a necessary condition.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
import support_bank as sb
from arithmetic_checks import core, need

n=sb.N0
hs=sb.history(n,149)
P=[F(3**z['s'],2**z['t']) for z in hs]
A,B=sb.INIT
q0=F(A*n+B,A)
initial=(core(q0.numerator),core(q0.denominator))
classes={}
for j in range(1,149):
    for i in range(j):
        q=F(hs[j]['x']-hs[i]['x'])/(P[j]-P[i])
        if q<=0:
            continue
        cc=(core(q.numerator),core(q.denominator))
        if 11%cc[1]==0:
            classes.setdefault(cc,dict(i=i,j=j,q=str(q)))
need(initial in classes,'initial class is an actual return class')
cuts=[sb.Cut(hs[t]) for t in range(71,150)]
Xmin=min(c.X for c in cuts)
Hmax=max(2*c.cap*c.cap*c.X for c in cuts)
cap=isqrt((Hmax+2*Xmin-1)//(2*Xmin))+1
need(2*cap*cap*Xmin>=Hmax,'superset height')
ts=sb.triples(Xmin,cap)
groups={}
for key,entries in sb.index(ts).items():
    for top,bottom,M,CS,face in entries:
        groups.setdefault((core(top),key),[]).append((top,bottom,M,CS,face))
arcs=[]
for src,sw in classes.items():
    U,V=src
    for dst,dw in classes.items():
        if src==dst or V%dst[1]:
            continue
        ratio=F(dst[0]*V,U*dst[1])
        R,S=ratio.numerator,ratio.denominator
        need(U%S==0,'source cancellation of allowed denominator classes')
        if (R,S) in groups:
            arcs.append(dict(src=list(src),dst=list(dst),R0=R,S0=S,
                incoming_return=sw,outgoing_return=dw,native_tuples=len(groups[(R,S)])))
initial_arcs=[e for e in arcs if tuple(e['src'])==initial]
consuming=[e for e in arcs if e['S0']>1]
plantings=[e for e in initial_arcs if e['S0']==1]
out=dict(source=n,initial=list(sb.INIT),initial_payment=71,classes=len(classes),
    tuple_superset=len(ts),all_nonnative_core_arcs=len(arcs),
    consuming_arcs=len(consuming),initial_arcs=len(initial_arcs),
    initial_planting_arcs=len(plantings),arcs=arcs)
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='arcs'},indent=2))
print('initial arcs',initial_arcs[:8])
print('consuming arcs',consuming[:8])
