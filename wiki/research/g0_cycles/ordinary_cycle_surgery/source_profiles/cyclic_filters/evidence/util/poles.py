"""Finite exact first tests of unit-evaluation pole filters; author checks only."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json

from .core import need


def power(z):
    z = Q(z)
    if z <= 0:
        return None
    a, b = z.numerator, z.denominator
    if a & (a - 1) or b & (b - 1):
        return None
    return a.bit_length() - b.bit_length()


def dyadic(z):
    d = Q(z).denominator
    return not d & (d - 1)


def inverse(e, pole, w=None):
    K, A = len(e), sum(e)
    B = [0]
    for a in e[:-1]:
        B.append(B[-1] + a)
    if w is None:
        w = [Q(2**a) for a in B]
    v = [sum(pole**(K-1-i)*w[i] for i in range(K)) / (2**A-pole**K)]
    for i in range(K-1):
        v.append(pole*v[-1]+w[i])
    need(2**A*v[0] == pole*v[-1]+w[-1], 'full inverse wrap')
    return B, w, v


def shift(v, n, A):
    K = len(v)
    return [2**(A*((i+n)//K))*v[(i+n)%K] for i in range(K)]


def order(m, r):
    if m == 1:
        return 1
    return next(d for d in range(1, r+1) if r % d == 0 and pow(2, d, m) == 1)


def rotations(e, f):
    return any(tuple(e[i:])+tuple(e[:i]) == tuple(f) for i in range(len(e)))


def candidate(e, pole, n, k, v):
    K, A = len(e), sum(e)
    raw = [a-Q(2)**k*b for a,b in zip(shift(v,n,A),v)]
    if not all(x > 0 for x in raw) and not all(x < 0 for x in raw):
        return None
    T = [x/raw[0] for x in raw]
    heights = [power(x) for x in T]
    if None in heights:
        return None
    f = [heights[(i+1)%K]+A*(i==K-1)-heights[i] for i in range(K)]
    if min(f) < 1:
        return None
    scalar = 1/raw[0]
    return dict(pole=pole,n=n,k=k,scalar=str(scalar),scalar_dyadic=dyadic(scalar),
                scalar_unit=power(abs(scalar)) is not None,
                raw_dyadic=all(dyadic(x) for x in raw), target=f,
                rotation=rotations(e,f),raw0=str(raw[0]))


def scan(e):
    K, A = len(e), sum(e)
    need(K < A < 2*K, 'mixed binary fixture')
    B, W, C0 = inverse(e,3)
    D = 2**A-3**K
    rho = C0[0]*D
    need(rho.denominator == 1, 'source cofactor integral')
    G = gcd(D, rho.numerator)
    b = D//G
    source = [b*C0[i]/W[i] for i in range(K)]
    need(all(x.denominator == 1 and x > 0 for x in source), 'changed-forcing source integral')
    out = dict(word=e,K=K,A=A,D=D,G=G,forcing=b,poles={})
    for pole, r in [(2,A-K),(4,2*K-A)]:
        _, _, v = inverse(e,pole)
        E = 2**r-1
        S = sum(2**(B[i]-i) for i in range(K)) if pole == 2 else sum(2**(r-(2*i-B[i])) for i in range(K))
        effective = E//gcd(E,S)
        ord2 = order(effective,r)
        need(v[0].denominator >> ((v[0].denominator & -v[0].denominator).bit_length()-1) == effective,
             'exact pole odd denominator')
        rows=[]
        dyadic_count=0
        for n in range(1,K):
            for t in range(1,r):
                k = n+t if pole == 2 else 2*n-t
                raw = [a-Q(2)**k*b for a,b in zip(shift(v,n,A),v)]
                gate = all(dyadic(z) for z in raw)
                need(gate == (t % ord2 == 0), 'complete effective-order equivalence')
                dyadic_count += gate
                row = candidate(e,pole,n,k,v)
                if row is None:
                    continue
                _, TW, TC = inverse(tuple(row['target']),3)
                ys = [b*TC[i]/TW[i] for i in range(K)]
                row['admitted'] = all(y.denominator == 1 for y in ys)
                row['source_min'] = str(min(source))
                row['target_min'] = str(min(ys))
                row['source_max'] = str(max(source))
                row['target_max'] = str(max(ys))
                if row['scalar_dyadic']:
                    need(row['admitted'], 'unit-evaluation forces target integrality')
                    if pole == 2:
                        windows=[B[(i+n)%K]+A*((i+n)//K)-B[i] for i in range(K)]
                        need(k == (min(windows) if Q(row['scalar']) > 0 else max(windows)),
                             'pole-two exact window extremum')
                rows.append(row)
        # The proof excludes all exterior parameters. Check both endpoints and
        # n=0 at a short boundary sample as author controls, not as coverage.
        boundary=[]
        for n in range(K):
            for t in [-2,-1,0,r,r+1,r+2]:
                k=n+t if pole==2 else 2*n-t
                row=candidate(e,pole,n,k,v)
                if row:
                    need(row['rotation'],'boundary only rotations')
                    boundary.append(row)
        wrongS=sum(2**(2*i-B[i]) for i in range(K)) if pole==4 else None
        out['poles'][pole] = dict(run_count=r,E=E,content=S,effective=effective,order=ord2,
            wrong_forward_content=wrongS,
            wrong_forward_effective=(E//gcd(E,wrongS)) if wrongS is not None else None,
            parameters=(K-1)*(r-1),raw_dyadic_parameters=dyadic_count,
            literal_rows=rows,boundary_rows=boundary)
    return out
