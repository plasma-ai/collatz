"""Native controls, exact repeated-cycle cancellation and the full prefix bound."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
REPO = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').exists())
BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'output'
OUT.mkdir(exist_ok=True)
MATCHED = REPO/'wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence'

sys.path.insert(0, str(MATCHED))
from util.controls import native
from util.sources import physical, Table, need

cases=[(5,3,-1),(17,3,-1),(13,5,1),(17,5,1),(19,3,5),
       (23,3,5),(187,3,5),(133,3,59),(217,3,59),(65,3,47),(1,3,1)]
controls=[]
for start,mult,forcing in cases:
    rec=native(start,mult,forcing)
    two=power=1
    c=0
    for e in rec['exponents']:
        c=mult*c+forcing*two
        power*=mult
        two*=2**e
    need(F(c,two-power)==start,'native closure')
    # Take this same complete physical cycle as P and F in the cancellation.
    # Its integer fixed point is start, so K=0, even on signed controls.
    K=c-start*(two-power)
    need(K==0,'native complete-row cancellation permits zero')
    controls.append(dict(start=start,multiplier=mult,forcing=forcing,
                         odd_period=len(rec['values']),K=K))

w=[0]*5+[7]*2
row=physical(w)
q=int(row['q'])
need(q>1,'nonintegral two-block calibration')
for i,e in enumerate(row['es']):
    need((3*row['nums'][i]+q)>>e==row['nums'][(i+1)%len(row['es'])],
         'full-forcing clearing follows the same physical cycle')

original=json.loads((BASE/'assets/word_419h.json').read_text())
tab=Table(physical(original))
tab.rotate(min(range(tab.m),key=lambda i:tab.ns[i]))
q=int(tab.q)
U=F(tab.k*2**tab.row['e'],3*int(tab.row['d']))
L=2**(2*tab.row['e']+1)
need(q*U <= F(tab.k*2**tab.row['e'],3) < L,'full-prefix rational reconstruction bound')
mod=L
res=((2**tab.sp[tab.m]-int(tab.cp[tab.m]))*pow(3**tab.m,-1,mod)) % mod
need(res == int(tab.ns[0])*pow(q,-1,mod) % mod,'closed source shares full prefix class')
need(res>=U,'the full-word class contains no height below U')
out=dict(native_controls=controls,
         two_block_cleared=dict(word=w,q=int(row['q']),all_rows=True),
         full_prefix=dict(q_bits=q.bit_length(),modulus_bits=L.bit_length(),
                          least_residue_bits=res.bit_length(),residue_above_U=True))
(OUT/'native_and_prefix.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
