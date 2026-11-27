"""Fraction-free function-field Padé solve for the stair; exact Q[t]."""
from support import pc, require
import json
import sys
import time
from flint import fmpz_poly as ZP, fmpq_poly as QP


def mono(e):
    return ZP([0] * e + [1])


def solve(m, n):
    started = time.monotonic()
    S = lambda s: s*s//4
    # Row monomials are units over Q(t); remove them before elimination.
    a = []
    for s in range(m, m+n):
        low = min(S(s-j) for j in range(n+1))
        a.append([mono(S(s-j)-low) for j in range(1,n+1)]
                 + [-mono(S(s)-low)])
    prev = ZP([1])
    for k in range(n-1):
        if not a[k][k]:
            p = next(i for i in range(k+1,n) if a[i][k])
            a[k], a[p] = a[p], a[k]
        pivot = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n+1):
                value = a[i][j]*pivot-a[i][k]*a[k][j]
                quo, rem = divmod(value,prev)
                require(not rem, 'not rem')
                a[i][j] = quo
            a[i][k] = ZP([])
        prev = pivot
    # Back-substitution with a common determinant denominator avoids
    # rational-function gcd at every scalar operation.
    den = a[-1][-2]
    nums = [ZP([]) for _ in range(n)]
    for i in reversed(range(n)):
        value = a[i][-1]*den
        for j in range(i+1,n): value -= a[i][j]*nums[j]
        nums[i],rem = divmod(value,a[i][i])
        require(not rem, 'not rem')
    common = den
    for v in nums: common = common.gcd(v)
    den,rem = divmod(den,common); require(not rem, 'not rem')
    nums = [divmod(v,common)[0] for v in nums]
    # Primitive polynomial identity, without an unpriced evaluation.
    Q = [den]+nums
    for s in range(m,m+n):
        require(not sum((Q[j]*mono(S(s-j)) for j in range(n+1)),ZP([])), 'not sum((Q[j]*mono(S(s-j)) for j in range(n+1)),ZP([]))')
    powers = [next(i for i,c in enumerate(v) if c) if v else None for v in Q]
    result = dict(m=m,n=n,seconds=time.monotonic()-started,
                  denominator_degree=den.degree(),
                  denominator_order=powers[0],
                  max_Q_degree=max(v.degree() for v in Q),
                  Q_orders=powers, Q_degrees=[v.degree() for v in Q],
                  denominator=[str(c) for c in den])
    if n<=8:
        result['Q']=[[str(c) for c in v] for v in Q]
    print(json.dumps({k:v for k,v in result.items() if k not in ('Q','denominator')}),flush=True)
    return result
