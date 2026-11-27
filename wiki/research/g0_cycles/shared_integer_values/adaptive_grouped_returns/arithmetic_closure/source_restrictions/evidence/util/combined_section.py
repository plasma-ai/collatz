"""Exact definition and finite test of the combined-section modulus L(w)."""
import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path
REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'output'
OUT.mkdir(exist_ok=True)
MATCHED = REPO/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'
sys.path.insert(0,str(MATCHED))
from util.sources import Table, physical, need
from util.images import section

words=json.loads((MATCHED/'assets/words.json').read_text())
t=Table(physical(words['coprime_contents_61']))
t.rotate(min(range(t.m),key=lambda i:t.ns[i]))
R,L=0,1
count=0
for i in range(t.k):
    p=int(t.pp[i])
    cp=int(t.cp[i])
    two=2**t.sp[i]
    for j in range(i+1,t.k):
        sec=section(t,i,j)
        need(sec['kind']=='line','no empty individual sections in this fixture')
        base=int(sec['base'][0])
        dx=int(sec['direction'][0])
        modulus=two*dx
        rhs=two*base-cp
        common=gcd(p,modulus)
        need(rhs % common==0,'pullback section meets ordinary initial heights')
        modulus//=common
        rr=(rhs//common)*pow(p//common,-1,modulus) % modulus
        common=gcd(L,modulus)
        need((rr-R) % common==0,'all pulled-back congruences compatible')
        extra=modulus//common
        if extra>1:
            z=((rr-R)//common)*pow(L//common,-1,extra) % extra
            R+=L*z
            L*=extra
            R%=L
        count+=1
q=int(t.q)
n=int(t.ns[0])
U=F(t.k*2**t.row['e'],3*int(t.row['d']))
need(gcd(L,q)==1,'rational reconstruction denominator is invertible')
need(R==n*pow(q,-1,L)%L,'true rational source has the combined residue')
out=dict(rectangles=count,L_bits=L.bit_length(),q_bits=q.bit_length(),
         U=str(U),R_bits=R.bit_length(),L_gt_qU=L>q*U,R_below_U=R<U,
         v2_L=(L&-L).bit_length()-1,odd_part=str(L//(L&-L)),
         all_sections_compatible=True)
(OUT/'combined_section.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
