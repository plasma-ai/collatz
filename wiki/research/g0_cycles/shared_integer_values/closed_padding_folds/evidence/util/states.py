"""Reachable chart states at an explicitly bounded dyadic clock range."""
from fractions import Fraction as F
from functools import lru_cache
from .shared import P, comp, decode, words, require
DEN=2187

def chart(s):
    n, m = s
    return (F(3230, DEN) * F(2) ** n, F(m, DEN * 2 ** max(-n - 1, 0)))

@lru_cache(None)
def targets(l, B):
    if B < l:
        return []
    return list(words(l, B))

def successors(s, a, clocks):
    n, m = s
    lam, mu = chart(s)
    l, B, C = P(a)
    out = []
    rest = 3 ** l * mu - lam * C
    for nn in clocks:
        BB = B + n - nn
        if BB < l:
            continue
        scale = DEN * 2 ** max(-nn - 1, 0)
        rr = rest * scale
        if rr.denominator != 1:
            continue
        rr = rr.numerator
        for N in targets(l, BB):
            num = scale * N + rr
            if num % 2 ** BB:
                continue
            mm = num // 2 ** BB
            if nn == -1:
                if mm % 2:
                    continue
            elif mm % 2 == 0:
                continue
            t = (nn, mm)
            ll, uu = chart(t)
            if 5 * ll + uu <= 1:
                continue
            w = decode(N, l, BB)
            lw, bw, cw = comp(*[(1, e, 1) for e in w])
            require(ll * F(3 ** l, 2 ** B) == F(3 ** lw, 2 ** bw) * lam, 'exact retained arithmetic obligation')
            require(ll * F(C, 2 ** B) + uu == F(3 ** lw * mu + cw, 2 ** bw), 'exact retained arithmetic obligation')
            out.append((t, w))
    return out
