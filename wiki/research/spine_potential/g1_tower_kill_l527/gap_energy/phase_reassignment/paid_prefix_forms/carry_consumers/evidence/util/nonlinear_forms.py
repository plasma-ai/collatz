"""Exact polynomial-in-source Hermite--Pade first tests.

Every word is a complete fixed-source prefix. No unbounded supplier is
inferred from finite prices. A unique least contribution certifies that
the source polynomial is nonzero for any odd endpoint realizing the word.
"""
from support import pc, require
import argparse
import json
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat

sys.set_int_max_str_digits(0)


def convolution(a, b, size):
    r = [F(0)]*size
    for i, x in enumerate(a):
        for j, y in enumerate(b[:size-i]):
            r[i+j] += x*y
    return r


def run(name, rows, degree, width, q=3, sign=1):
    start = time.monotonic()
    N = len(rows)
    m = N-degree*(width+1)+1
    require(m >= 1, 'm >= 1')
    h = min([r['D'] for r in rows]+[r['next_depth'] for r in rows])
    z = F(1 << (h+1), q**h)
    c = []
    phase = K = carry = 0
    u0 = int(rows[0]['u'])
    for i, r in enumerate(rows):
        require(q**r['D']*int(r['u'])+sign*int(r['C']) == int(r['v']) << r['k'], "q**r['D']*int(r['u'])+sign*int(r['C']) == int(r['v']) << r['k']")
        if i:
            require(int(r['u']) == int(rows[i-1]['v']), "int(r['u']) == int(rows[i-1]['v'])")
        if q == 5:
            require((int(r['u']) << r['depth']) % 3 == 1, "(int(r['u']) << r['depth']) % 3 == 1")
            require((int(r['v']) << r['next_depth']) % 3 == 1, "(int(r['v']) << r['next_depth']) % 3 == 1")
        phase += r['D']
        c.append(int(r['C'])*F(2)**(K-i*(h+1))*F(q)**((i+1)*h-phase))
        carry = q**r['D']*carry+sign*int(r['C'])*(1 << K)
        K += r['k']
    endpoint = int(rows[-1]['v'])
    require(q**phase*u0+carry == endpoint << K, 'q**phase*u0+carry == endpoint << K')
    f = pc.ev(c, z)
    E = F(1 << K)*F(q)**(h-phase)*endpoint
    require(q**h*u0+sign*f == E, 'q**h*u0+sign*f == E')
    powers = [[F(1)]+[F(0)]*(N-1), c]
    for _ in range(2, degree+1):
        powers.append(convolution(powers[-1], c, N))
    cols = [(j, k) for j in range(1, degree+1) for k in range(width+1)]
    mat = fmpq_mat([[str(powers[j][s-k] if s >= k else 0) for j, k in cols]
                    for s in range(m, N)])
    rr, rank = mat.rref()
    pivots = []
    for i in range(N-m):
        p = next((k for k in range(len(cols)) if rr[i,k]), None)
        if p is not None:
            pivots.append((i,p))
    free = next(k for k in reversed(range(len(cols))) if k not in [p for _,p in pivots])
    sol = [F(0)]*len(cols)
    sol[free] = F(1)
    for i, p in pivots:
        sol[p] = -F(str(rr[i,free]))
    polynomials = [[F(0)]*m]+[[F(0)]*(width+1) for _ in range(degree)]
    for (j,k),a in zip(cols,sol):
        polynomials[j][k] = a
    coefficients = [sum((a*powers[j][s-k] for (j,k),a in zip(cols,sol) if s >= k), F(0))
                    for s in range(N)]
    require(all(x == 0 for x in coefficients[m:]), 'all(x == 0 for x in coefficients[m:])')
    polynomials[0] = [-x for x in coefficients[:m]]
    evaluated = [pc.ev(p,z) for p in polynomials]
    residual = sum((a*f**j for j,a in enumerate(evaluated)), F(0))
    # f - sign*E = -sign*q^h*u0; the signs of all corrections remain.
    endcoeff = [(-sign)**ell * sum((math.comb(j,ell)*evaluated[j]*f**(j-ell)
                  for j in range(ell, degree+1)), F(0)) for ell in range(1,degree+1)]
    source_coeff = [a*(-sign*q**h)**j for j,a in enumerate(evaluated)]
    lhs = pc.ev(source_coeff, F(u0))
    rhs = residual+sum((a*E**ell for ell,a in enumerate(endcoeff,1)), F(0))
    require(lhs == rhs, 'lhs == rhs')
    den = math.lcm(*(a.denominator for a in source_coeff))
    integers = [int(den*a) for a in source_coeff]
    G = math.gcd(*integers)
    require(G > 0, 'G > 0')
    primitive = [a//G for a in integers]
    vals = [pc.valuation_or_none(residual)]+[
        ell*K+pc.v2(a) if a else None for ell,a in enumerate(endcoeff,1)]
    finite = [v for v in vals if v is not None]
    raw = min(finite)
    unique = finite.count(raw) == 1
    V = raw+pc.v2(den)-pc.v2(G)
    L = pc.ev([F(a) for a in primitive], F(u0))
    require(L.denominator == 1, 'L.denominator == 1')
    require(L == F(den,G)*lhs, 'L == F(den,G)*lhs')
    require(L == 0 or pc.v2(L) >= V, 'L == 0 or pc.v2(L) >= V')
    if unique:
        require(L and pc.v2(L) == V, 'L and pc.v2(L) == V')
    signs = {1 if a > 0 else -1 for a in primitive if a}
    sign_certificate = len(signs) == 1
    M = max(abs(a) for a in primitive)
    actual_degree = max(j for j,a in enumerate(primitive) if a)
    require(abs(L) <= M*(u0+1)**actual_degree, 'abs(L) <= M*(u0+1)**actual_degree')
    gain = V-math.log2(M)
    per_degree = gain/actual_degree if actual_degree else None
    if L and V >= 0:
        require((1 << V) <= M*(u0+1)**actual_degree, '(1 << V) <= M*(u0+1)**actual_degree')
    result = dict(name=name,N=N,m=m,width=width,degree=degree,actual_degree=actual_degree,
        q=q,sign=sign,h=h,K=K,phase=phase,rank=rank,
        Q=[[str(a) for a in p] for p in polynomials],coefficients=[str(a) for a in primitive],
        denominator=str(den),common=str(G),endpoint=str(endpoint),source=str(u0),
        source_bits=u0.bit_length(),contribution_valuations=vals,V=V,
        unique_least=unique,same_sign=sign_certificate,nonzero_on_actual=L!=0,
        height_bits=M.bit_length(),gain=gain,gain_per_degree=per_degree,
        seconds=time.monotonic()-start)
    print(name,'d',degree,'w',width,'m',m,'V',V,'height',M.bit_length(),
          'gain/d',round(per_degree,4) if per_degree is not None else None,
          'unique',unique,'same sign',sign_certificate,'sec',round(result['seconds'],2),flush=True)
    return result
