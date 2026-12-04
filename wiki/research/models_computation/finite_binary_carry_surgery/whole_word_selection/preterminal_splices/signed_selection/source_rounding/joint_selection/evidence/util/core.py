"""Exact affine words, full native phases and fixed-signature libraries."""

from fractions import Fraction
from itertools import combinations


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def affine(w, mult=3):
    a, s, q = (1, 0, 1)
    for b in w:
        if b == "1":
            a, s = (mult * a, mult * s + q)
        q *= 2
    return (a, s, q)


def phase(w, mult=3, offset=1):
    a, s, q = affine(w, mult)
    if q == a:
        return None
    x = Fraction(offset * s, q - a)
    out = []
    for b in w:
        out.append(x)
        x = (mult * x + offset) / 2 if b == "1" else x / 2
    check(x == out[0], "closure")
    return out


def integral(w, mult=3, offset=1):
    xs = phase(w, mult, offset)
    return (
        xs is not None
        and min(xs) > 0
        and all((x.denominator == 1 and int(x) % 2 == int(b) for x, b in zip(xs, w)))
    )


def canon(w):
    return min(w[r:] + w[:r] for r in range(len(w)))


def primitive(w):
    return all(w != w[r:] + w[:r] for r in range(1, len(w)) if len(w) % r == 0)


def words(p, k):
    for indices in combinations(range(p), k):
        ss = set(indices)
        yield "".join("1" if i in ss else "0" for i in range(p))


def numerical_set(p, k):
    out = {}
    for w in words(p, k):
        s = affine(w)[1]
        check(s not in out, "numerator injectivity over fixed signature")
        out[s] = w
    return out
