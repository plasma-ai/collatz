"""Positive words, exact carries and cyclic primitive rank."""

import itertools
from math import gcd
from fractions import Fraction


def comps(K, A):
    for cuts in itertools.combinations(range(1, A), K - 1):
        prev = 0
        w = []
        for c in cuts + (A,):
            w.append(c - prev)
            prev = c
        yield tuple(w)


def carry(w, m):
    K = len(w)
    S = 0
    C = 0
    for i, e in enumerate(w):
        C += m ** (K - 1 - i) * 2**S
        S += e
    return C


def canon(w):
    return min((w[j:] + w[:j] for j in range(len(w))))


def prim(w):
    K = len(w)
    for p in range(1, K + 1):
        if K % p == 0 and w == w[:p] * (K // p):
            return w[:p]


def info(w, m):
    """conductor q (of the presented word), primitive word, rank."""
    K = len(w)
    A = sum(w)
    D = 2**A - m**K
    pw = prim(w)
    k = len(pw)
    a = sum(pw)
    d = 2**a - m**k
    vals = []
    for j in range(k):
        r = pw[j:] + pw[:j]
        vals.append(Fraction(carry(r, m), d))
    q = vals[0].denominator
    for v in vals:
        q = q * v.denominator // gcd(q, v.denominator)
    return (q, pw, (k, max(vals)))


def heights(w):
    K = len(w)
    A = sum(w)
    g = gcd(K, A)
    K1, A1 = (K // g, A // g)
    S = 0
    pts = []
    for i, e in enumerate(w):
        pts.append((i, S, A1 * i - K1 * S))
        S += e
    return (pts, K1, A1, g)
