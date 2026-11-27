"""Exact phase-source tests; no actual Collatz realization is asserted.

Test a dual average of value rows, then a primitive four-column relation
with source bounded away from zero and only linear coefficient growth.
All cells, rows, sources and first values use Fraction arithmetic.
"""

from __future__ import annotations

import math
from fractions import Fraction as Q

from .common import need


def phase(s, base=3):
    p, k = (1, 0)
    while p < 2**s:
        p *= base
        k += 1
    return (Q(p, 2**s), k)


def row(R, x, s):
    H, _ = phase(s)
    y = H * x
    return int(R * y) if y < 3 else 3 * int(R * y / 3)


def boundaries(R, m):
    out = {Q(1), Q(3)}
    for s in range(m + 1):
        H, _ = phase(s)
        change = 3 / H
        if 1 < change < 3:
            out.add(change)
        for k in range(1, math.ceil(3 * R) + 1):
            b = Q(k) / (R * H)
            if 1 < b < min(Q(3), change):
                out.add(b)
            b = Q(3 * k) / (R * H)
            if max(Q(1), change) < b < 3:
                out.add(b)
    return sorted(out)


def average_range(R, q):
    """Exact extrema of (sum N_s/H_s)/x, including one-sided values."""
    events = {}
    for s in range(q):
        H, _ = phase(s)
        bs = boundaries_one(R, H)
        last = row(R, (bs[0] + bs[1]) / 2, s)
        for i in range(1, len(bs) - 1):
            nxt = row(R, (bs[i] + bs[i + 1]) / 2, s)
            events[bs[i]] = events.get(bs[i], Q(0)) + Q(nxt - last) / H
            last = nxt
    bs = [Q(1)] + sorted(events) + [Q(3)]
    test = (bs[0] + bs[1]) / 2
    total = sum(Q(row(R, test, s)) / phase(s)[0] for s in range(q))
    lo, hi = (None, None)
    for i in range(len(bs) - 1):
        a, b = bs[i : i + 2]
        lower, upper = (total / b, total / a)
        lo = lower if lo is None else min(lo, lower)
        hi = upper if hi is None else max(hi, upper)
        if i + 1 < len(bs) - 1:
            total += events[b]
    return ((hi - lo) / (hi + lo), len(bs) - 1)


def boundaries_one(R, H):
    out = {Q(1), Q(3)}
    change = 3 / H
    if 1 < change < 3:
        out.add(change)
    for k in range(1, math.ceil(3 * R) + 1):
        b = Q(k) / (R * H)
        if 1 < b < min(Q(3), change):
            out.add(b)
        b = Q(3 * k) / (R * H)
        if max(Q(1), change) < b < 3:
            out.add(b)
    return sorted(out)


def amplify(R, m):
    bs = boundaries(R, m)
    a, b = max(zip(bs, bs[1:]), key=lambda ab: ab[1] - ab[0])
    width = b - a
    xs = [a + width * j / 10 for j in (2, 1, 9, 7)]
    delta1, delta2 = (xs[0] - xs[1], xs[2] - xs[3])
    p = max(1, math.ceil((1 - delta2) / (delta1 + delta2)))
    gamma = [p, -p, p + 1, -p - 1]
    need(math.gcd(*gamma) == 1, 'source_phase: math.gcd(*gamma) == 1')
    source = sum((g * x for g, x in zip(gamma, xs)))
    need(
        1 <= source < 1 + delta1 + delta2,
        'source_phase: 1 <= source < 1 + delta1 + delta2',
    )
    values = [sum((g * row(R, x, s) for g, x in zip(gamma, xs))) for s in range(m + 1)]
    need(values == [0] * (m + 1), 'source_phase: values == [0] * (m + 1)')
    first = first_odd = None
    for s in range(m + 1, 20 * m + 101):
        value = sum((g * row(R, x, s) for g, x in zip(gamma, xs)))
        if value and first is None:
            first = [s, value]
        if value % 2:
            first_odd = [s, value]
            break
    need(
        first is not None and first_odd is not None,
        'source_phase: first is not None and first_odd is not None',
    )
    return dict(
        R=str(R),
        m=m,
        cells=len(bs) - 1,
        width=str(width),
        phases=list(map(str, xs)),
        gamma=gamma,
        l1=sum(map(abs, gamma)),
        source=str(source),
        first_nonzero=first,
        first_odd=first_odd,
    )


def run():
    qs = [8, 19, 65, 84, 485]
    averages = []
    amplifiers = []
    for R in [Q(1), Q(6, 5), Q(2), Q(7, 3)]:
        for q in qs:
            err, cells = average_range(R, q)
            averages.append(
                dict(
                    R=str(R),
                    q=q,
                    cells=cells,
                    relative_error=str(err),
                    q_error=float(q * err),
                )
            )
        for m in [4, 8, 16, 32, 64, 128]:
            amplifiers.append(amplify(R, m))
    out = dict(averages=averages, amplifiers=amplifiers)
    return out
