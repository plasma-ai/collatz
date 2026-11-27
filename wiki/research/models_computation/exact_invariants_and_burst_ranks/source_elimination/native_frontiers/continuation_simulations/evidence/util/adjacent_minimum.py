"""Independent exact cutoff for the actual adjacent one-block obstruction.

No sign comparison between two huge block outputs is needed. A strict
one-block decrease from x>1 requires a<v. Its positive integral endpoint
also forces v<N+7. The least roots are monotone and reach N+7 at a
checked finite precision, with a_v>=v throughout the preceding range.
"""
import json
from pathlib import Path
from fractions import Fraction as Q
from simulation_core import need
from first_tests import layer
from block_responses import roots
from lift_core import N,A0,B0,K0,state_mod,affine_sign,price

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
full=layer((A0,B0,K0),12)
x=(2**26,-131171006,12)
y=(2**26,-130639565,12)
need(x in full and y in full,'both states in the complete actual frontier')
need(y[1]-x[1]==3**12,'actual adjacent states y=x+1')
need(state_mod(x,1)==1 and state_mod(y,1)==2,'actual O branch belongs to y')
need(affine_sign(Q(x[0],3**12)-128,Q(x[1],3**12)+1)<0,
     'x+1<2^(N+7)')
need(affine_sign(Q(x[0],3**12),Q(x[1],3**12)-1)>0,'x>1')
right=(2*y[0],2*y[1]-3**12,13)
need(price(x)>0 and price(y)>0 and price(right)>0,
     'every named endpoint remains above the unchanged original')
cutoff=N+7
initial=[]
terminal=None
for a,v,p in roots(x,4800,cutoff):
    if v<=14:initial.append({'v':v,'least_wait':a})
    if a>=cutoff:
        terminal={'v':v,'least_wait':str(a),'period':str(p)}
        break
    need(a>=v,'no root in the necessary a<v range')
need(terminal is not None,'full cutoff reached, not assumed at precision4800')
out={'scope':'All native E^a O^v at this actual x, a>=0 and v>=1: endpoint>=x. Empty response has endpoint x. This is not an all-word failure.',
     'x':list(map(str,x)),'y':list(map(str,y)),
     'left_prefix':full[x],'right_prefix':full[y],
     'N':str(N),'necessary_bound':'a<v<N+7',
     'initial_roots':initial,'terminal_root':terminal,
     'cutoff':str(cutoff),'right_O_endpoint':list(map(str,right)),
     'original_price_sign':price(right)}
(OUT/'adjacent_minimum.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'initial_roots':initial,'terminal_v':terminal['v'],
                  'terminal_wait_bits':int(terminal['least_wait']).bit_length(),
                  'unchanged_original_price_sign':price(right)}))
