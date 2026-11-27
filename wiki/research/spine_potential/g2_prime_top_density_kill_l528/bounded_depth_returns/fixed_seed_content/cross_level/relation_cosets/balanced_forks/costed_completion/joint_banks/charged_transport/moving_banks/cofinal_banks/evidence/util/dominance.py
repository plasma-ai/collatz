"""Finite control of fixed-pair, far-third double-root height transport.

The proof is conditional on DIV and C_t having a positive finite limit.
Finite quinary data tests the algebra; it proves neither hypothesis forever.
"""
from fractions import Fraction
import json
from math import log2
from pathlib import Path
import sys

UTIL = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.insert(0,str(UTIL))
import arithmetic as ar
import kernels as ker


def run():
    z=22
    H=ker.generalized_history(z,2200,5,1,False)
    E=[e for e in ker.generalized_exits(z,H) if e['u']-e['T']==1 and e['b']>0]
    front=E[:2]
    result=[]
    for cutoff in (40,100,300,700,1500,2000):
        third=next(e for e in E[2:] if e['T']>=cutoff)
        bank=front+[third]
        w,A,h=ker.double_kernel(z,bank)
        row=ker.mix(w,ker.rows(z,bank,H,1))
        if not ker.val(row,z):
            raise AssertionError('finite nonzero first failure')
        Q=ar.Qfrac(row,z)
        C=Fraction(H[third['T']][2],third['a'])
        cap=Fraction(abs(ker.val(row,z)),abs(row[0])+abs(row[1]))
        if not Q<=cap<=z:
            raise AssertionError('full primitive height retained')
        result.append(dict(times=[e['T'] for e in bank],C=float(C),
                           output_slope=float(Fraction(row[1],row[0])),
                           value_height_ratio=float(cap),
                           limit_prediction=float((z+C)/(1+C)),
                           Q_log2=log2(Q.numerator)-log2(Q.denominator),
                           price_bits=ker.price(w,z,bank).bit_length()))
    return result
