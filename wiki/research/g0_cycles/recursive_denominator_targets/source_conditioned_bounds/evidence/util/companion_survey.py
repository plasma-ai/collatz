"""Complete finite R[1/6]-multiple tests in two coprime cells.

The counts have no random-distribution or ordinary-coverage interpretation.
Every accepted quotient is multiplied back in the original algebra.
"""
from math import gcd

from audit import need
from multiples import comps, canon, poly, mulmat, det, free6, solve, smooth6


def run(k, a):
    need(gcd(k,a)==1 and 2**a>3**k, "positive coprime cell")
    e=a-k
    neck={}
    for w in comps(a,k):
        cw=canon(w)
        if cw not in neck:
            coeff=poly(cw,k,a)
            norm=free6(det(mulmat(coeff,k)))
            need(norm>0,"nonzero field norm")
            neck[cw]=(coeff,norm)
    binary=[w for w in neck if max(w)<=2]
    lower=[w for w in neck if sum(x>1 for x in w)<e]
    rows=[]
    for w in binary:
        coeff,norm=neck[w]
        matrix=mulmat(coeff,k)
        has_unit=has_proper=False
        witness=None
        for t in lower:
            target,nt=neck[t]
            if nt%norm:
                continue
            quotient=solve(matrix,target)
            if all(smooth6(x) for x in quotient):
                need(all(sum(matrix[i][j]*quotient[j] for j in range(k))==target[i]
                         for i in range(k)), "exact quotient back multiplication")
                has_unit |= nt==norm
                has_proper |= nt!=norm
                if witness is None:
                    witness=dict(target=t,quotient=[str(x) for x in quotient],norm_ratio=nt//norm)
        rows.append(dict(word=w,norm_free6=norm,unit=has_unit,proper=has_proper,witness=witness))
    big=[r for r in rows if r['norm_free6']>=len(lower)]
    return dict(K=k,A=a,necklaces=len(neck),lower_necklaces=len(lower),binary=len(binary),
                with_multiple=sum(r['unit'] or r['proper'] for r in rows),
                large_norm=len(big),large_with_multiple=sum(r['unit'] or r['proper'] for r in big),
                large_with_unit=sum(r['unit'] for r in big),rows=rows)
