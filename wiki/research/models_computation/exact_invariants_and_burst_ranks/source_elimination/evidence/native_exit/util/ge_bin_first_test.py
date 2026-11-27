"""Exact local maps/guards for GE_bin; no infinite positive-integer exclusion."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
from core import need,T,val
from runtime import OUT
words=['1101110','1110110'];rows=[]
for w in words:
    a,c,d=1,0,1
    for ch in w:
        if ch=='1':a,c=3*a,3*c+d
        d*=2
    residues=[]
    for r in range(d):
        x=r;bits=''
        for _ in w:bits+=str(x&1);x=T(x)
        if bits==w:residues.append(r)
    need(a==243 and d==128 and c>0 and len(residues)==1,'native expanding block')
    r=residues[0];x=r+128;start=x;depths=[]
    for ch in w:
        depths.append(val(x+1,2));need(x&1==int(ch),'literal guard witness');x=T(x)
    need(128*x==243*start+c and max(depths)==3,'full affine map and witnessed depths')
    # The point of depth3 is internal to this word; preceding/following blocks
    # cannot extend an odd run because every block ends with0.
    cyc=w+w
    runs=[]
    for i in range(7):
        k=0
        while cyc[i+k]=='1':k+=1
        runs.append(k)
    need(max(runs)==3 and runs==depths,'exact depths forced by any block continuation')
    rows.append(dict(word=w,a=a,c=c,d=d,residue=r,depths=runs,
                     witness=[start,x],fixed_point=[F(c,d-a).numerator,F(c,d-a).denominator]))
out=dict(blocks=rows,common_slope=[243,128],
         scope='local guards, divergence conditional on infinite native concatenation, eventual periodicity excluded; GE_bin open')
(OUT/'ge_bin_first_test.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
