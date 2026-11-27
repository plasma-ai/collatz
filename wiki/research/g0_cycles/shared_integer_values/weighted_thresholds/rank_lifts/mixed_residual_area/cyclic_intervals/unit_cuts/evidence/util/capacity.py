"""Short prefix residue checks and rational uniform envelope."""

from __future__ import annotations

from fractions import Fraction as F
from math import comb

from util.graph import graph


def compositions(total, n):
    if n == 1:
        if total >= 1:
            yield (total,)
        return
    for e in range(1, total - n + 2):
        for rest in compositions(total - e, n - 1):
            yield ((e,) + rest)


def residue(word):
    B = s = 0
    for e in word:
        B = 3 * B + (1 << s)
        s += e
    mod = 1 << s + 1
    return (((1 << s) - B) * pow(3 ** len(word), -1, mod) % mod, mod)


def prefix_test(d, n, m):
    vs, edges = graph(d)
    t = (12 * d & -12 * d).bit_length() - 1
    if not m < t:
        raise ValueError('Exact check: m < t')
    by_exp = {}
    for h in vs:
        for v, e in edges[h].items():
            by_exp.setdefault(e, {}).setdefault(v, set()).add(h)
    words = initials = 0
    hist = {}
    for s in range(n, m + 1):
        hist[s] = dict(words=0, nonempty=0, total_initials=0)
        for word in compositions(s, n):
            S = set(vs)
            for e in reversed(word):
                rev = by_exp.get(e, {})
                S = set().union(*(rev.get(v, set()) for v in S)) if S else set()
            r, mod = residue(word)
            if not all((h % mod == r for h in S)):
                raise ValueError('Exact check: all((h % mod == r for h in S))')
            if not len(S) <= (12 * d - 1) // mod + 1:
                raise ValueError('Exact check: len(S) <= (12 * d - 1) // mod + 1')
            words += 1
            initials += len(S)
            hist[s]['words'] += 1
            hist[s]['nonempty'] += bool(S)
            hist[s]['total_initials'] += len(S)
    if not words == comb(m, n):
        raise ValueError('Exact check: words == comb(m, n)')
    return dict(d=d, n=n, m=m, words=words, total_initials=initials, hist=hist)


def bound(d, L, n, m):
    t = (12 * d & -12 * d).bit_length() - 1
    if not (m < t and 5 * (m + 1) > 8 * n):
        raise ValueError('Exact check: m < t and 5 * (m + 1) > 8 * n')
    B = sum((comb(s - 1, n - 1) * (L // (1 << s + 1) + 1) for s in range(n, m + 1)))
    R = F(t, 2)
    return ((m + 1) * B + n * R) / F(5 * (m + 1) - 8 * n, 5)


def rational_envelope(j):
    r = F(65536, 84375)
    return 8 * (8 * j + 1) * r**j + F(5 * j * (8 * j + 1), 2 * (1 << 8 * j - 1))
