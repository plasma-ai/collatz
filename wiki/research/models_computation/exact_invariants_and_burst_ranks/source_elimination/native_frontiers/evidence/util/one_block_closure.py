"""Replay the held one-block exclusion only at the least fractional entry."""
import json
from pathlib import Path
from lift_core import A0,B0,K0,N,first_roots,ymod,price,state_mod,need

OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
roots=first_roots(4800)
cutoff=next((v for v,(a,p) in enumerate(roots,1) if a>=N),None)
need(cutoff is not None,'global cutoff reached, not a precision cap')
need(ymod(1)==1,'zero-wait odd run unavailable')
rows=[]
for v,(a,p) in enumerate(roots[:cutoff-1],1):
    if a>=v:continue
    state=(A0<<(a+v), ((B0<<a)+3**K0)*(1<<v)-3**(K0+v),K0+v)
    residue=state_mod(state,4)
    relation=price(state)
    need(relation>=0,'every least admissible potentially contracting word unpaid')
    rows.append({'v':v,'a':a,'state':[str(x) for x in state],
                 'residue_mod81':residue,'price_comparison':relation})
a=roots[cutoff-1][0]
need((pow(2,a,3**cutoff)*ymod(cutoff)+1)%3**cutoff==0,'independent cutoff guard')
out={'complete':True,'cutoff_v':cutoff,'a_ge_N':a>=N,
     'previous_a_lt_N':roots[cutoff-2][0]<N,'candidate_rows':rows,
     'scope':'all E^a O^v from the one actual y; all waits and lengths'}
(OUT/'one_block_closure.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out),flush=True)
