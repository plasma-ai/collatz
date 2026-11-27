"""Exact tests for the repaired Bernoulli barrier and the diagonal-source lift."""

from phase_guard import require
from collections import defaultdict
from itertools import combinations_with_replacement
from math import factorial, gcd


def lift(xs, a=3):
    A = [1 << len(xs)]
    for x in xs:
        A.append(A[-1] * (a if x % 2 else 1) // 2)
    require(
        all(
            (
                A[t] % (1 << len(xs) - t) == 0 and A[t] // (1 << len(xs) - t) % 2
                for t in range(len(xs))
            )
        ),
        'all((A[t] % (1 << len(xs) - t) == 0 and A[t] // (1 << len(xs) - t) % 2 for t in range(len(xs))))',
    )
    return A


def moment_gap(xs, r, a=3):
    A = lift(xs, a)
    actual = defaultdict(int)
    generic = defaultdict(int)
    fact = factorial(r)
    for word in combinations_with_replacement(range(len(xs)), r):
        count = [word.count(t) for t in range(len(xs))]
        mult = fact
        for c in count:
            mult //= factorial(c)
        tm = sum(word)
        xx = sum((xs[t] for t in word))
        aa = sum((A[t] for t in word))
        actual[tm, xx] += mult
        generic[tm, xx, aa] += mult
    ma = sum((v * v for v in actual.values()))
    mg = sum((v * v for v in generic.values()))
    require(ma >= mg, 'ma >= mg')
    return dict(r=r, actual=ma, generic=mg, gap=ma - mg)


def primitive_four_relation(xs):
    a = xs[0] - 2 * xs[1] + xs[2]
    b = 2 * xs[0] - 3 * xs[1] + xs[3]
    g = gcd(a, b)
    if g == 0:
        return None
    c = [(b - 2 * a) // g, (3 * a - 2 * b) // g, b // g, -a // g]
    require(
        sum(c) == 0
        and sum((t * c[t] for t in range(4))) == 0
        and (sum((xs[t] * c[t] for t in range(4))) == 0),
        'sum(c) == 0 and sum((t * c[t] for t in range(4))) == 0 and (sum((xs[t] * c[t] for t in range(4))) == 0)',
    )
    return c
