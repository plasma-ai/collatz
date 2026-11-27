"""Exact source and paid-pair calculations, for author exploration only."""
from __future__ import annotations

from math import gcd


def need(condition, label):
    if not condition:
        raise RuntimeError(label)


def valuation(n, p):
    need(n != 0, "valuation of zero")
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def strip(n):
    need(n != 0, "nonzero difference")
    n = abs(n)
    a = valuation(n, 2)
    n >>= a
    b = valuation(n, 3)
    return n // 3**b, a, b


def numerator(word, mult=3):
    n, a = 0, 0
    for e in word:
        n = mult*n + (1 << a)
        a += e
    return n


def source(word, mult=3, sign=1):
    D = (1 << sum(word)) - mult**len(word)
    need(sign*D > 0, "positive source")
    n = numerator(word, mult)
    G = gcd(n, D)
    c = abs(D)//G * sign
    xs = []
    x = n//G
    for e in word:
        xs.append(x)
        z = mult*x+c
        need(z > 0 and valuation(z, 2) == e, "exact source row")
        x = z >> e
    need(x == xs[0], "full source seam")
    return c, xs, D, G


def row(x, c, mult=3):
    z = mult*x+c
    need(z > 0, "positive image")
    e = valuation(z, 2)
    return z >> e, e


def rank(word):
    return sum(word)-len(word), sum(e > 1 for e in word)


def excursion(y, c, source_rank, limit=5000, mult=3):
    states, exps, seen = [], [], {}
    x = y
    for t in range(limit+1):
        if x < abs(c):
            return dict(kind="subunit", time=t, endpoint=x,
                        word=exps, states=states)
        if x == abs(c):
            return dict(kind="base", time=t, endpoint=x,
                        word=exps, states=states)
        if x in seen:
            j = seen[x]
            rw = exps[j:]
            rr = rank(rw)
            return dict(kind="lower" if rr < source_rank else "same_or_higher",
                        time=t, transient=j, loop_word=rw, loop_rank=rr,
                        loop_min=min(states[j:]), word=exps, states=states)
        seen[x] = t
        states.append(x)
        x, e = row(x, c, mult)
        exps.append(e)
    return dict(kind="unresolved", time=limit, endpoint=x)
