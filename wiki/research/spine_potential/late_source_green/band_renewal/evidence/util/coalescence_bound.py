"""Exact first test of the fixed-depth coalescence obstruction.

For K>b and z=3^(1/4), the all-odd atom gives
 R_b >= 3^(K-b) / [2^(b+1) z^b sum_(d<=b+1) binom(K,d) z^(-d)].
R_b is the pointwise ratio P^b mu / P^b nu. Here finite rational
enclosures certify b=0,...,12 and b=64 fail the allowed A at K=256.
"""
import json
from fractions import Fraction
from math import comb,isqrt
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)

S=1<<80
def enclosure(n):
    r=isqrt(isqrt(n*S**4))
    if not (r ** 4 <= n * S ** 4 < (r + 1) ** 4):
        raise AssertionError('failed: r ** 4 <= n * S ** 4 < (r + 1) ** 4')
    return Fraction(r,S),Fraction(r+1,S)

zl,zu=enclosure(3)
_,twou=enclosure(2)
K=256
Aupper=Fraction(9,10)*(2*twou/(1+zl))**K
rows=[]
for b in [*range(13),64]:
    tail_upper=sum(Fraction(comb(K,d),1)/zl**d for d in range(b+2))
    lower=Fraction(3**(K-b),2**(b+1))/(zu**b*tail_upper)
    if not (lower > Aupper):
        raise AssertionError('failed: lower > Aupper')
    rows.append(dict(K=K,b=b,ratio_lower=float(lower),allowed_A_upper=float(Aupper)))
(OUTPUT / 'coalescence_bound.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows))
