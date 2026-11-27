"""Exact Laurent polynomial head-existence test; no lift-height inference."""

from __future__ import annotations
import functools
import itertools
import math

from model import P, phi_bits
from core import require


@functools.lru_cache(None)
def perms(n):
    return [
        (p, (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n)))
        for p in itertools.permutations(range(n))
    ]


def primitive_laurent(p, strip_y=True):
    coeff = list(map(int, p.coeffs()))
    if not coeff:
        return P([])
    start = next(i for i, a in enumerate(coeff) if a) if strip_y else 0
    g = math.gcd(*coeff)
    if coeff[-1] < 0:
        g = -g
    return P([a // g for a in coeff[start:]])


def test(n, bits, profile=False):
    ph = phi_bits(n, bits)

    @functools.lru_cache(None)
    def minor(rr, cc):
        exps = {}
        for p, s in perms(len(rr)):
            e = sum(ph[rr[i] - cc[p[i]]] for i in range(len(rr)))
            if profile:
                e += sum(n * n - k * k // 4 for k in cc)
            exps[e] = exps.get(e, 0) + s
        a = [0] * (max(exps, default=-1) + 1)
        for e, c in exps.items():
            a[e] = c
        return primitive_laurent(P(a), strip_y=not profile)

    @functools.lru_cache(None)
    def rank_chart(h):
        cols = tuple(range(h, 2 * n + 1))
        for r in range(min(n, len(cols)), 0, -1):
            for rr in itertools.combinations(range(1, n + 1), r):
                for cc in itertools.combinations(cols, r):
                    if minor(rr, cc):
                        return r, rr
        return 0, ()

    def dgcd(rr, h):
        g = P([])
        for cc in itertools.combinations(range(h, 2 * n + 1), len(rr)):
            g = g.gcd(minor(rr, cc))
            if g == P([1]):
                break
        return primitive_laurent(g, strip_y=not profile)

    heads = []
    ratios = []
    orders = {}
    for h in range(2 * n):
        r0, rr0 = rank_chart(h)
        r, rr = rank_chart(h + 1)
        if r0 != r:
            ratios.append(None)
            continue
        require(r > 0, "nonzero monomial columns")
        before, after = dgcd(rr, h), dgcd(rr, h + 1)
        require(before and after, "same-rank nonzero determinant ideals")
        quo, rem = divmod(after, before)
        require(not rem, "suffix determinant ideal inclusion")
        ratios.append([[i, int(quo[i])] for i in range(quo.degree() + 1) if quo[i]])
        supp = [i for i in range(quo.degree() + 1) if quo[i]]
        if len(supp) == 1:
            heads.append(h)
            orders[h] = supp[0]
    return dict(
        heads=heads, first=heads[0] if heads else None, orders=orders, quotients=ratios
    )
