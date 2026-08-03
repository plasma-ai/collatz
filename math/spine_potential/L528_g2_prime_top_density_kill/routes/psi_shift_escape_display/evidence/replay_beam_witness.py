#!/usr/bin/env python3
"""Independent exact replay of the saved beam witness."""
import json, math, pathlib
from fractions import Fraction

here=pathlib.Path(__file__).resolve().parent
w=json.loads((here/'beam_verdict.json').read_text())['witness'];assert w
blocks=[tuple(x) for x in w['blocks']]
D=N=c=0;states=[]
for d,g in blocks:
    c=3**d*c+(1<<N)*(3**d-2**d);D+=d;N+=d+g;states.append((D,N,c,g))
rows=[];ledger=Fraction(0)
for idx,(D,N,c,gcur) in enumerate(states[:-1],start=1):
    q=3**D;M=1<<N;ledger+=Fraction(M,q);dn=blocks[idx][0]
    n=(-c*pow(q,-1,M))%M or M;x=(q*n+c)//M
    t=(-(x+1)*pow(q,-1,1<<dn))%(1<<dn);h2=3*dn<=2*gcur+10
    Md=M<<dn;nplus=(-(c+M)*pow(q,-1,Md))%Md or Md
    G=(q*nplus+c+M)//Md;Z=Fraction(G*M,q)
    assert (nplus-n)//M==t
    if h2: assert t==0
    rows.append({'j':idx,'next_d':dn,'g_current':gcur,'H2_2':h2,'t':t,
                 'rho':D*math.log2(3)-N,'log2_Z':math.log2(Z.numerator)-math.log2(Z.denominator)})
out={'replay':'PASS','prefixes':len(rows),'h2':sum(r['H2_2'] for r in rows),
     'h2_nonzero':sum(r['H2_2'] and r['t']!=0 for r in rows),
     'nonh2_nonzero':sum((not r['H2_2']) and r['t']!=0 for r in rows),
     'final_rho':rows[-1]['rho'],'finite_ledger_partial_float':float(ledger),
     'min_h2_log2_Z':min(r['log2_Z'] for r in rows if r['H2_2']),
     'max_h2_log2_Z':max(r['log2_Z'] for r in rows if r['H2_2']),
     'rows':rows}
(here/'beam_replay.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
