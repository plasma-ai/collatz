"""Exact rational cutoffs after the source clock forces a lost factor g.

Only a necessary inequality is tested. These numbers do not assert that
there are high seed events or closed sources inside the remaining cone.
"""
from pathlib import Path
import json


def cutoff(J,g):
    p=3**J+2**J;q=3**J
    # lambda=log2(3), 7/5 < lambda < 8/5.
    # (4/3)^(5H) < p^8/(32*q^5*3^5*g^7) is necessary.
    lhs=32*q**5*3**5*g**7;rhs=p**8
    H=0
    while lhs<rhs:
        lhs*=4**5;rhs*=3**5;H+=1
    return max(H,1)


def main():
    rows=[]
    for J in [1,2,4,8,16,32,64,128,256,512,1024]:
        for g in [1,7,15,21,255]:
            H0=cutoff(J,g)
            Hmin=J+g.bit_length()
            rows.append(dict(J=J,lost_factor_minimum=g,H_lower=Hmin,H_upper_exclusive=H0,
                             interval_not_empty=Hmin<H0))
    # The repair's finite cutoff still grows with J in every relevant class.
    if not all(r['interval_not_empty'] for r in rows if r['J']>=64):
        raise ArithmeticError('exact necessary cone diagnostic')
    return rows
