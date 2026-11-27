"""Exact finite-lookahead injectivity for large resonant rational carry scales.

Only residue sets of size 4^J are built, never the enormous real carry window.
"""
from itertools import product
import json

def cylinders(J):
    mod=128**J
    vals=[]
    for word in product((0,1),repeat=J):
        c=-sum((106+e)*128**i*pow(243,-i-1,mod) for i,e in enumerate(word))%mod
        m=c
        for e in word:
            num=243*m+106+e
            if num%128:raise ArithmeticError('incorrect cylinder residue')
            m=num//128
        vals.append((c,word[0]))
    return vals

def ambiguity(exponent,J):
    mod=128**J;b=pow(3,exponent,mod)
    seen={};ambiguous=set()
    vals=cylinders(J)
    for c,e in vals:
        for cp,ep in vals:
            f=(b*cp-c)%mod;label=(e,ep)
            if f in seen and seen[f]!=label:ambiguous.add(f)
            else:seen[f]=label
    return len(ambiguous)

rows=[]
for k in (1,23,46,82,105,128,256,512,1024):
    ex=32*k
    counts=[]
    for J in range(1,8):
        n=ambiguity(ex,J);counts.append(n)
        if n==0:break
    rows.append(dict(k=k,exponent=ex,ambiguous_residue_counts=counts,
                     resolved_at=J if counts[-1]==0 else None))
print(json.dumps(rows,indent=2))
if any(row['resolved_at'] is None for row in rows):
    raise SystemExit('lookahead did not certify a listed finite scale')
