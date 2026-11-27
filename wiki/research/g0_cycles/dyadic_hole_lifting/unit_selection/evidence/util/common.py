"""Literal reconstruction and exact coefficient operations for the retained probes."""

from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
import json
from tools import Checker

ROOT = Path(__file__).resolve().parents[7]
ASSET = (
    ROOT
    / 'wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/assets/refuting_words.json'
)
CHECKER = Checker(quiet=True)
QUADS = (
    (4, 5, 6, 7),
    (8, 9, 10, 11),
    (13, 14, 15, 16),
    (19, 20, 21, 22),
    (23, 24, 25, 26),
    (32, 33, 34, 35),
    (36, 37, 38, 39),
)


def need(ok, message):
    CHECKER.check(message, bool(ok))
    if not ok:
        raise ArithmeticError(message)


def strip(n):
    n = abs(n)
    if n:
        n //= n & -n
        while n % 3 == 0:
            n //= 3
    return n


def reconstruct(w, q=3, c=1):
    C = A = 0
    for a in w:
        C = q * C + c * (1 << A)
        A += a
    x = Fraction(C, (1 << A) - q ** len(w))
    xs = []
    for a in w:
        need(x > 0 and x.numerator % 2 and x.denominator % 2, 'positive odd state')
        xs.append(x)
        y = q * x + c
        need(
            y > 0 and (y.numerator & -y.numerator).bit_length() - 1 == a, 'literal row'
        )
        x = y / (1 << a)
    need(x == xs[0] and len(set(xs)) == len(xs), 'primitive closure')
    d = lcm(*(x.denominator for x in xs))
    ns = [int(x * d) for x in xs]
    need(all((Fraction(n, d) == x for n, x in zip(ns, xs))), 'exact common numerators')
    return (xs, d, ns)


def data(name):
    raw = json.loads(ASSET.read_text())[name]
    w = [a for a, r in raw for _ in range(r)]
    xs, d, ns = reconstruct(w)
    H = max(((n // d).bit_length() - 1 for n in ns))
    ts = [H - ((n // d).bit_length() - 1) for n in ns]
    ls = [1 << t for t in ts]
    un = [n * l for n, l in zip(ns, ls)]
    return (w, d, ns, ts, ls, un)


def canonical(ids, ls, un):
    ids = tuple(sorted(ids, key=un.__getitem__))
    i, j, k = ids
    c = (ls[j] - ls[k], ls[k] - ls[i], ls[i] - ls[j])
    g = gcd(*c)
    if not g:
        c, g = ((1, -2, 1), 1)
    return dict(zip(ids, (v // g for v in c)))


def mixed(P, Q, p, q):
    ids = sorted(P.keys() | Q.keys())
    c = [p * P.get(i, 0) + q * Q.get(i, 0) for i in ids]
    g = gcd(*c)
    if not g:
        return {}
    return {i: v // g for i, v in zip(ids, c) if v}


def value(c, un):
    return sum((v * un[i] for i, v in c.items()))


def zero_vector(quad, ls, un):

    def delta(ids):
        i, j, k = ids
        return (
            (ls[j] - ls[k]) * un[i] + (ls[k] - ls[i]) * un[j] + (ls[i] - ls[j]) * un[k]
        )

    c = [(-1) ** j * delta(quad[:j] + quad[j + 1 :]) for j in range(4)]
    g = gcd(*c)
    need(g > 0, 'nonzero cofactor vector')
    return dict(zip(quad, (v // g for v in c)))
