"""Slow-gap irrationality first test at one fixed formal point per family.

Exact truncations of three infinite, fully specified words. No changing finite
realizer is substituted for their two-adic values.
"""
from fractions import Fraction
from pathlib import Path
from math import isqrt
import json

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(parents=True,exist_ok=True)

from joint_common import require

def even_length(kind,d):
    floor_alpha_d=(3**d).bit_length()-1-d
    if kind=='contracting':
        return 7*(d+1)//5
    if kind=='critical':
        return floor_alpha_d
    if kind=='expanding':
        return floor_alpha_d-1
    raise ValueError(kind)

out=[]
for kind in ('contracting','critical','expanding'):
    k=E=time=0
    total=Fraction(0)
    coeff2=1
    rows=[]
    factors=[]
    for i in range(1,101):
        d=i+8
        e=even_length(kind,d)
        require(e>=1 and 2*e<3*(d+1),'positive even length and complete future score')
        # Deep-anchor scores decrease; later even symbols are not pd.
        require(3-2*(d+e)<0,'future anchor scores strictly decrease')
        pd_last=(2*d+2*e-3)//5
        min_pd=d-min(d-1,pd_last)
        require(min_pd>=1,'every pd point in the block has the declared depth')
        # At the start of the next run, normalize (y+1) by 2^(d+1).
        A=Fraction(3**d,2**(d+e))
        factor=A/2
        forcing=Fraction(1,2**(d+1))-Fraction(1,2**(d+e+1))
        factors.append(factor)
        if kind=='critical':
            require(Fraction(1,2)<=factor<1,'critical normalized factor')
            if len(factors)>=2:
                require(factors[-1]*factors[-2]<=Fraction(3,4),'two-step normalized contraction')
        if kind=='expanding':
            require(1<=factor<2,'one-even-shorter normalized expansion')
        # Deposit at odd index k+d; the omitted next deposit has valuation
        # k+d+(d+1)+E+e, strictly smaller than every later tail term.
        k+=d
        term=Fraction(2**(k+E)*(2**e-1),3**k)
        coeff2+=(2**E*(2**e-1))**2
        total+=term
        E+=e
        error_v=k+d+1+E
        H=total.denominator+total.numerator
        raw_a=3**(k+1)
        raw_b=raw_a*total
        require(raw_b.denominator==1,'complete integer original image')
        raw_b=int(raw_b)
        full_norm2=(coeff2 << (2*(k+1)))+raw_a**2+raw_b**2
        require(full_norm2<=2*(raw_a+raw_b)**2,'complete growing coefficient weight is paid')
        joint_margin=error_v-isqrt(2*full_norm2).bit_length()
        unit_margin=error_v-isqrt(2*(coeff2+raw_a**2+raw_b**2)).bit_length()
        row=dict(i=i,d=d,e=e,k=k,E=E,min_pd_depth=min_pd,
                 multiplier=str(A),normalized_factor=str(factor),
                 forcing=str(forcing),error_valuation=error_v,
                 height_bits=H.bit_length(),truncation_margin=error_v-H.bit_length(),
                 full_grade=k+1,full_order=k+d+1,weight_bits=k+1,
                 joint_guaranteed_margin=joint_margin,
                 unit_weight_joint_margin=unit_margin,
                 real_sum_upper=(total.numerator+total.denominator-1)//total.denominator)
        if i in (1,5,10,20,40,60,80,100):
            rows.append(row)
        time+=d+e
    out.append(dict(kind=kind,rows=rows))
    print(kind,[(r['i'],r['truncation_margin'],r['joint_guaranteed_margin'],r['min_pd_depth'])
                for r in rows],flush=True)
(HERE/'formal_truncations.json').write_text(json.dumps(out,indent=2))

if __name__ == "__main__":
    from common import C
    raise SystemExit(C.finish())
