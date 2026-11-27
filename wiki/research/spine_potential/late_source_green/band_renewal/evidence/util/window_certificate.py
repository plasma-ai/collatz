"""Certify the finite window with rational fourth-root enclosures.

For the low-odd-count images, discard only their nonnegative RHS (never
their LHS). For every other image Y >= 3^o >= 2^s, its next s-bit mean is
exactly kappa^s. Thus this checks the actual FF inequality, not merely a
comparison with an unconditional free mean.
"""
import json
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)

S=1<<80
def root_interval(n):
    a=isqrt(isqrt(n*S**4))
    if not (a ** 4 <= n * S ** 4 < (a + 1) ** 4):
        raise AssertionError('failed: a ** 4 <= n * S ** 4 < (a + 1) ** 4')
    return F(a,S),F(a+1,S)

a0,a1=root_interval(2)
b0,b1=root_interval(3)
rows=[]
for K in range(30,37):
    data=json.loads((OUTPUT / f'window{K}_12.json').read_text())
    if not (data['K'] == K and data['M'] == 12):
        raise AssertionError("failed: data['K'] == K and data['M'] == 12")
    if not (data['hist'][0][:K + 1] == [comb(K, o) for o in range(K + 1)]):
        raise AssertionError("failed: data['hist'][0][:K + 1] == [comb(K, o) for o in range(K + 1)]")
    for s in range(1,13):
        hist=data['hist'][s]
        if not (sum(hist) == 1 << K):
            raise AssertionError('failed: sum(hist) == 1 << K')
        h=0
        while 3**h < 1<<s:
            h+=1
        P1=sum(count*b1**o for o,count in enumerate(hist))
        H0=sum(comb(K,o)*b0**o for o in range(h,K+1))
        # Upper bound for the sufficient FF coefficient A*kappa^K.
        # C=2^(s-K)*2^(-K/4)*P*(1+3^(1/4))^(K-s)/H.
        if not (K >= s):
            raise AssertionError('failed: K >= s')
        C=F(1,1<<(K-s))*P1*(1+b1)**(K-s)/(a0**K*H0)
        if not (C < F(9, 10)):
            raise AssertionError('failed: C < F(9, 10)')
        rows.append(dict(K=K,s=s,high_odd_threshold=h,coefficient_upper=float(C)))
(OUTPUT / 'window_certificate.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(dict(cases=len(rows),maximum=max(rows,key=lambda r:r['coefficient_upper']),
                     certified_delta='9/10',scope='30<=K<=36, 1<=s<=12, q=1/4')))
