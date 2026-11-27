"""Exact least original-coordinate price at a requested raw precision."""

from math import gcd, isqrt
from fractions import Fraction
import arithmetic as mb
import kernels as pk
import lattices as pl


def price(w, rho):
    return sum((abs(x) * p for x, p in zip(w, rho)))


def add(U, V, s, t):
    return tuple((s * u + t * v for u, v in zip(U, V)))


def cheapest(z, R, basis, rho, K):
    eu, ev = [pk.val(pk.mix(w, R[-1]), z) for w in basis]
    h = gcd(eu, ev)
    L = max(0, K - mb.v2(h))
    mod = 2**L
    a, b = (eu // h, ev // h)
    if L == 0:
        B = basis
    elif a % 2:
        r = -b * pow(a, -1, mod) % mod
        B = [tuple((mod * x for x in basis[0])), add(*basis, r, 1)]
    else:
        r = -a * pow(b, -1, mod) % mod
        B = [add(*basis, 1, r), tuple((mod * x for x in basis[1]))]
    U, V = pl.gauss(B, rho)
    FU, FV = [pk.mix(w, R[-1]) for w in (U, V)]
    lamU, lamV = [pk.mix(w, R[0])[0] for w in (U, V)]
    valU, valV = [pk.val(F, z) for F in (FU, FV)]
    good = lambda s, t: bool(s * lamU + t * lamV) and bool(s * valU + t * valV)
    starters = [(s, t) for s, t in ((1, 0), (0, 1), (1, 1), (1, -1)) if good(s, t)]
    pk.check(starters, 'two forbidden lines cannot cover four directions')
    C = min((price(add(U, V, s, t), rho) for s, t in starters))
    aa = pl.gram(U, U, rho)
    bb = pl.gram(U, V, rho)
    cc = pl.gram(V, V, rho)
    det = aa * cc - bb * bb
    pk.check(det > 0, 'positive weighted Gram determinant')
    tmax = isqrt(C * C * aa // det)
    best = None
    win = None
    tested = 0
    for t in range(-tmax, tmax + 1):
        roots = {-t * v // u for u, v in zip(U, V) if u}
        ss = {r + d for r in roots for d in (-2, -1, 0, 1, 2, 3)}
        for s in ss:
            if not good(s, t):
                continue
            w = add(U, V, s, t)
            cost = price(w, rho)
            if cost > C or (best is not None and cost > best):
                continue
            F = tuple((s * f + t * g for f, g in zip(FU, FV)))
            e = pk.val(F, z)
            pk.check(e % 2**K == 0, 'requested raw precision')
            Q = mb.Qfrac(F, z)
            tested += 1
            if (
                best is None
                or cost < best
                or (cost == best and Q > Fraction(*win['Q']))
            ):
                g = gcd(*F)
                best = cost
                win = dict(
                    K=K,
                    weights=w,
                    cost=cost,
                    Q=pk.rat(Q),
                    row=F,
                    content=g,
                    primitive=[x // g for x in F],
                    value=e // g,
                    raw_precision=mb.v2(e),
                    primitive_precision=mb.v2(e // g),
                    initial_multiplier=s * lamU + t * lamV,
                )
    pk.check(win is not None, 'minimum retained')
    return (win, dict(tmax=tmax, tested=tested))
