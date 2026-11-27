"""Repair: row reductions whose rational multipliers are dyadic integral.

Align generator evaluations first. Degree reduction may use an odd denominator
but may never divide by two. This preserves the evaluation ideal at a=3.
"""

from __future__ import annotations

from flint import fmpq_poly

from .exact import require
from .formal import lead, vp


def v2q(c):
    return vp(c.numerator, 2) - vp(c.denominator, 2)


def signature(r):
    d, p = lead(r)
    return (d, p, v2q(r[p][d])) if d >= 0 else (-1, p, 0)


def reduce(rows, labels):
    a = fmpq_poly([0, 1])
    steps = 0
    while True:
        found = None
        for i in range(len(rows)):
            d, p, v = signature(rows[i])
            if d < 0:
                continue
            for j in range(i):
                e, q, w = signature(rows[j])
                if e < 0 or p != q:
                    continue
                if d >= e and v >= w:
                    found = (i, j, d, e, p)
                    break
                if e >= d and w >= v:
                    found = (j, i, e, d, p)
                    break
            if found:
                break
        if found is None:
            return (rows, labels, steps)
        i, j, d, e, p = found
        old = lead(rows[i])
        ratio = rows[i][p][d] / rows[j][p][e]
        require(v2q(ratio) >= 0, 'exact obligation: v2q(ratio) >= 0')
        factor = a ** (d - e) * ratio
        rows[i] = [x - factor * y for x, y in zip(rows[i], rows[j])]
        labels[i] ^= (v2q(ratio) == 0) * labels[j]
        require(lead(rows[i]) < old, 'exact obligation: lead(rows[i]) < old')
        steps += 1
        if steps > 30000:
            raise RuntimeError('first test step cap')
