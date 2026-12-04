"""Exact rational identities and explicitly scoped fixtures."""

from fractions import Fraction as F
from itertools import combinations


def affine(w):
    a, b = (F(1), F(0))
    for e in w:
        a, b = (3 * a / 2**e, (3 * b + 1) / 2**e)
    return (a, b)


def co(f, g):
    return (g[0] * f[0], g[0] * f[1] + g[1])


def iv(f):
    return (1 / f[0], -f[1] / f[0])


def at(f, x):
    return f[0] * x + f[1]


def comps(E, n):
    for c in combinations(range(1, E), n - 1):
        a = (0,) + c + (E,)
        yield tuple((a[i + 1] - a[i] for i in range(n)))


def strip6(d):
    for p in (2, 3):
        while d % p == 0:
            d //= p
    return d


def decode(N, n, E):
    if N.denominator != 1:
        return
    N = int(N)
    out = []
    S = 0
    for k in range(n, 1, -1):
        t = N - 3 ** (k - 1)
        if t <= 0:
            return
        a = (t & -t).bit_length() - 1
        if a < 1:
            return
        out.append(a)
        S += a
        N = t >> a
    if N != 1 or E <= S:
        return
    return tuple(out + [E - S])


def prods(w, H):
    out = []
    a, b = H
    for e in w:
        a, b = (3 * a, 3 * b + 1)
        out.append((a, b))
        a, b = (a / 2**e, b / 2**e)
    return out
