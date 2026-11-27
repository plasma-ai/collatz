"""Exact single-source obstruction test for a proposed 11K reset clock.

For the positive band-reset cost at h, a retained source E in B_K gives
cost^4 >= 2^(4(J(T^h E)-K)-h) * 3^o_h(E). No complete-band census is used.
"""
import json
from fractions import Fraction
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)

def necessary(E, multiple=11):
    K=E.bit_length()-1
    x,o=E,0
    first=None
    for t in range(multiple*K+1):
        J=x.bit_length()-1
        exponent=4*(J-K)-t
        value=Fraction(3**o)*Fraction(2)**exponent
        if t>=K and first is None and value<Fraction(9,10)**4:
            first=t
        if t==multiple*K:
            return dict(E=E,K=K,t=t,x=x,o=o,first_atom_below_point9=first,
                        necessary_cost=float(value)**.25,
                        contradicts_point9=value>Fraction(9,10)**4,
                        fourth_num=value.numerator,fourth_den=value.denominator)
        o+=x&1
        x=(3*x+1)//2 if x&1 else x//2

rows=[necessary(E) for E in [13,20,27,31,81809,63728127,319804831]]
moving=[necessary((1<<(K+1))-1) for K in range(9,257)]
out=dict(retained=rows,moving_violations=[x for x in moving if x['contradicts_point9']],
         moving_tested_K=[9,256])
if not (3 ** 178 > 879 ** 4 * 2 ** 243):
    raise AssertionError('failed: 3 ** 178 > 879 ** 4 * 2 ** 243')
E=63728127
K=E.bit_length()-1
x,o=E,0
for t in range(1001):
    J=x.bit_length()-1
    v=Fraction(3**o)*Fraction(2)**(4*(J-K)-t)
    if t>=K and v<Fraction(9,10)**4:
        out['record_first_possible_reset']=dict(E=E,t=t,x=x,o=o,J=J,
                                                necessary_cost=float(v)**.25)
        break
    if t>=K:
        if not (v > Fraction(9, 10) ** 4):
            raise AssertionError('failed: v > Fraction(9, 10) ** 4')
    o+=x&1
    x=(3*x+1)//2 if x&1 else x//2
if not (out['record_first_possible_reset']['t'] == 378):
    raise AssertionError("failed: out['record_first_possible_reset']['t'] == 378")
(OUTPUT / 'delayed_reset_controls.json').write_text(json.dumps(out,indent=2)+'\n')
for x in rows: print({k:v for k,v in x.items() if k not in ('fourth_num','fourth_den')})
print('moving violations',len(out['moving_violations']))
print('record first possible reset',out['record_first_possible_reset'])
for x in out['moving_violations'][:12]:
    print({k:v for k,v in x.items() if k not in ('fourth_num','fourth_den')})
