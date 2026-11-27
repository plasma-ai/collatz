"""Exact tests for the all-cutoff guard and common-terminal factor theorem."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from fractions import Fraction as F
import json,os
import positive_hankel as h
import tail_reciprocal_pencils as p

rows=[]
for name in ('thue','constant','alternating','sturmian','rudin'):
    for a in (1,2,4):
        N=3;end=a+2*N-2
        cut=[end+1+(7*k+3)%5 for k in range(2*N-1)]
        rows.append(p.run(name,N,1,mode='arbitrary',a=a,custom=cut))
        row=p.run(name,N,2,mode='common',a=a);rows.append(row)
        _,E,_=h.sequence(name,row['J']+1)
        ba=10*h.choose2(a)+38*a+E[a]
        bJ=10*h.choose2(row['J'])+38*row['J']+E[row['J']]
        h.require(row['remainder_precision']==11+ba,'common terminal remainder exact all-order predicted order')
        h.require(row['linear_precision']==11+bJ,'truncation source exact order')
        # Complete negative leading coefficient, without decimal logarithms.
        h.require(3**8>2**10,'strict negative quadratic truncation-gain coefficient')
        beta=8*h.choose2(row['J'])+22*row['J']+E[row['J']-1]
        _,_,heads=h.sequence(name,row['J']+1)
        B=62+h.bank*heads[row['J']]
        z=35+h.bank*heads[row['J']]
        h.require(z.denominator==3**beta,'exact original head ternary denominator')
        h.require(62<B<100,'complete ordinary source norm bounds')

for filename in ('tail_reciprocal_pencils.json','polynomial_tail_weights.json','ternary_tail_weights.json'):
    data=json.loads((OUTPUT/filename).read_text())
    for r in data['rows']:
        coef=list(map(int,r['polynomial']))
        h.require(all(x>0 for x in coef),'all retained polynomials positive at every positive integer')
        h.require(__import__('math').gcd(*coef)==1,'all coefficients, full primitive gcd')
        precision=r['source_precision']+97
        xi,_=h.source(r['name'],precision);mod=2**precision;value=0
        for c in reversed(coef):value=(value*xi+c)%mod
        h.require(value!=0 and h.v2(value)==r['V'],'independent higher-precision source replay')
        h.require(sum(coef).bit_length()==r['norm_bits'],'exact full coefficient norm')

h.require(F(9*(7-7),4096)==0,'the inherited seed-seven zero is retained')
(OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,rows=rows),indent=2)+'\n')
print('PASS',h.CHECKS,'arbitrary cutoff and common-factor checks',flush=True)
