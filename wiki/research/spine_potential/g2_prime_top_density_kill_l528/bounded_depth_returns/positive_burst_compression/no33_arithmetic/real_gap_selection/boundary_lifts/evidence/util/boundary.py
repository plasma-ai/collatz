"""Exact boundary-quotient germ tests on integral polynomial rows."""

import itertools
import json
from fractions import Fraction as F
from common import *
from lattices import deep, shift, WORDS


def vp(a, p=2):
    if not a:
        return None
    a = abs(int(a))
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def boundary(n, ph, row):
    return (
        row[0],
        sum((mono(ph[n + 1 - k]) * p for k, p in enumerate(row) if k), ZERO),
    )


def determinant(n, ph, left, right):
    a, b = boundary(n, ph, left)
    c, d = boundary(n, ph, right)
    return a * d - b * c


def germ_stats(poly):
    if not poly:
        return dict(order=None, minimum=None, terms=[], actual=None)
    terms = [
        (3 * a + vp(poly[a]), a, int(poly[a]))
        for a in range(poly.degree() + 1)
        if poly[a]
    ]
    low = min((t[0] for t in terms))
    actual = vp(
        sum(
            (
                int(poly[a]) * 8**a * 9 ** (poly.degree() - a)
                for a in range(poly.degree() + 1)
            )
        )
    )
    return dict(
        order=min((t[1] for t in terms)),
        minimum=low,
        terms=[(a, c) for v, a, c in terms if v == low],
        actual=actual,
    )
