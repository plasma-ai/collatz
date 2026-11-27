"""Shared exact arithmetic for the boundary-moment (three-donor) first test."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def carry(w, q=3):
    c, x = 0, 1
    for a in w:
        c = q * c + x
        x *= 2 ** a
    return c


def disc(w, q=3):
    return 2 ** sum(w) - q ** len(w)


def orbit(w, q=3, k=1):
    x = F(k * carry(w, q), disc(w, q))
    z, ans = x, []
    for a in w:
        ans.append(z)
        z = (q * z + k) / 2 ** a
    need(z == x, 'closure')
    return ans


def decode(c, n, A, q=3):
    """Word t of length n, exponent sum A, with carry c (multiplier q), or None."""
    w = []
    while n > 1:
        e = c - q ** (n - 1)
        if e <= 0 or e % 2:
            return None
        a = (e & -e).bit_length() - 1
        w.append(a)
        A -= a
        c = e >> a
        n -= 1
        if A < n:
            return None
    if c != 1 or A < 1:
        return None
    return tuple(w + [A])


def canon(w):
    return min(tuple(w[i:] + w[:i]) for i in range(len(w)))


def primitive(w):
    l = len(w)
    return all(tuple(w[d:] + w[:d]) != tuple(w) for d in range(1, l) if l % d == 0)


def prefix_sums(w, length):
    """S[p][i] = exponent sum of the i letters of w^inf starting at phase p."""
    l = len(w)
    out = []
    for p in range(l):
        s, row = 0, [0]
        for i in range(length):
            s += w[(p + i) % l]
            row.append(s)
        out.append(row)
    return out


def is_pow2(n):
    return n > 0 and n & (n - 1) == 0
