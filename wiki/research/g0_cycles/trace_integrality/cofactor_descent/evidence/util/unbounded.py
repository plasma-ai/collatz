"""Exact test of an explicit unbounded-run family of rational near cycles."""
from fractions import Fraction
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
P = HERE/"output"
rows = []
for k in (7,11,17,23,41,113,307):
    a = (3**k).bit_length()
    a += a % 2  # least even A with 2**A > 3**K
    t = a-k
    ee = [r + (k if r<t and r%2==0 else 0) for r in range(k)]
    ai = pow(a,-1,k)
    idx = {(-n*ai)%k:n for n in ee}
    es = [(idx[(i+1)%k]-idx[i]+a)//k for i in range(k)]
    if min(es)<1:
        raise ArithmeticError('family word positivity')
    c,s=0,0
    for i,e in enumerate(es):
        c += 3**(k-1-i)*2**s
        s += e
    d = 2**a-3**k
    b = d//gcd(c,d)
    if b != d:
        raise ArithmeticError('family numerator is not a full-D unit')
    x = b*c//d
    xs=[]
    for e in es:
        xs.append(x)
        n=3*x+b
        if (n & -n).bit_length()-1 != e:
            raise ArithmeticError('literal family exponent')
        x=n>>e
    if x!=xs[0] or max(xs)>=8*min(xs):
        raise ArithmeticError('family closure or near spread')
    ee.sort()
    r=1+sum(v!=u+1 for u,v in zip(ee,ee[1:]))
    if r != (t if t%2 else t-1):
        raise ArithmeticError('run formula')
    rows.append({'K':k,'A':a,'R':r,'b':b,'minimum_over_b':str(Fraction(min(xs),b)),
                 'spread':str(Fraction(max(xs),min(xs))), 'word':es})
(P/'unbounded.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps([{key:value for key,value in r.items() if key not in ('word','b')}
                  for r in rows],indent=2))
