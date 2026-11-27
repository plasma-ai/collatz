"""Actual native cycles satisfy each prefix and complementary-content row."""
import json
import sys
from math import gcd
from pathlib import Path
REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'output'
OUT.mkdir(exist_ok=True)
MATCHED = REPO/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'
sys.path.insert(0,str(MATCHED))
from util.controls import native
from util.sources import need

cases=[(5,3,-1),(17,3,-1),(13,5,1),(17,5,1),(19,3,5),
       (23,3,5),(187,3,5),(133,3,59),(217,3,59),(65,3,47),(1,3,1)]
out=[]
for start,a,b in cases:
    rec=native(start,a,b)
    xs,es=rec['values'],rec['exponents']
    m=len(xs);checked=0
    for i in range(m):
        p,t,c=1,1,0
        for j in range(1,m+1):
            p,t,c=a*p,t*2**es[(i+j-1)%m],a*c+b*t
            M,Y=xs[i],xs[(i+j)%m]
            need(p*M+c==t*Y,'same native prefix')
            need((p*M+c)%(2*t)==t,'actual odd prefix congruence')
            pp,tt,cc=1,1,0
            for k in range(j,m):
                pp,tt,cc=a*pp,tt*2**es[(i+k)%m],a*cc+b*tt
            if j==m:continue
            g=gcd(tt-pp,cc)
            need((Y-M)%g==0,'complementary content survives')
            need(((p-t)*M+c)%(t*g)==0,'joint prefix/content section contains actual M')
            checked+=1
    out.append(dict(start=start,multiplier=a,forcing=b,odd_period=m,
                    simultaneous_sections=checked,all_survive=True))
(OUT/'control_refinement.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
