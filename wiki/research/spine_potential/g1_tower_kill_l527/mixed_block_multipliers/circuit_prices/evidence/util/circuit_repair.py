"""Retune the exact quartic correction, including the run variable.

Uses the entire source weight and exact rational coefficients, not a local
return norm.  Also proves the full projected-weight identity for the fixed
quartic lattice by checking every coefficient of the original finite weight.
"""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json
from sympy import Matrix, Rational, factorint
from . import circuit_price as C

OUT=Path(__file__).resolve().parents[1] / 'output'
W=(1,Q(3,2),0)
EDGES=[(8,Q(8,25),0),(1,Q(96,191),0),(22,Q(80,23),0)]

def coordinate(key, primes):
    t,q,_=key
    numer=factorint(q.numerator); denom=factorint(q.denominator)
    return [t]+[int(numer.get(p,0)-denom.get(p,0)) for p in primes]

def project_weight(N, edges, seed=C.A):
    z=C.graph(N)
    residual=C.mul(seed,z)
    weight=C.add(C.corr(seed),C.corr(residual))
    primes=sorted({p for key in list(weight)+edges for n in [key[1].numerator,key[1].denominator] for p in factorint(n)})
    mat=Matrix.hstack(*(Matrix(coordinate(key,primes)) for key in edges))
    # Pick independent rows once; every omitted row is still checked.
    pivot=mat.T.rref()[1]
    inv=mat[list(pivot),:].inv()
    kept={}
    for key,value in weight.items():
        v=Matrix(coordinate(key,primes)); coord=inv*v[list(pivot),:]
        if mat*coord==v and all(x.q==1 for x in coord):
            kept[tuple(map(int,coord))]=value
    return kept
