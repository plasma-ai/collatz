"""Exact local parity-rank tests for a fixed-refinement H2 supplier.

These are ideal phase functions, not positive integer infinite orbits.
The bridge to actual pd starts is the written limiting-phase argument.
"""

from fractions import Fraction as F
from math import ceil, floor


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def phase(s, base=3):
    p, k = 1, 0
    while p < 2**s:
        p *= base
        k += 1
    return k, F(p, 2**s)


def value(H, y, s, base=3):
    k, ratio = phase(s, base)
    x = y / H
    return floor(y * ratio) if x * ratio < base else floor(y * ratio / base)


def rank2(vectors):
    pivots = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in pivots:
                v ^= pivots[p]
            else:
                pivots[p] = v
                break
    return len(pivots)


def jumps(H, left, right, order, base=3):
    lo, hi = H * left, H * right
    events = {}
    for s in range(order + 1):
        k, ratio = phase(s, base)
        clock = base * H / ratio
        branches = [
            (lo, min(hi, clock), F(1, 1) / ratio),
            (max(lo, clock), hi, F(base, 1) / ratio),
        ]
        for a, b, spacing in branches:
            if a >= b:
                continue
            for j in range(floor(a / spacing) + 1, ceil(b / spacing)):
                y = j * spacing
                require(a < y < b, 'interior integer jump')
                events[y] = events.get(y, 0) ^ (1 << s)
        if lo < clock < hi:
            jump = floor(H) - (ceil(base * H) - 1)
            if jump % 2:
                events[clock] = events.get(clock, 0) ^ (1 << s)
    return events


def v3(q):
    a, b = q.numerator, q.denominator
    va = vb = 0
    while a % 3 == 0:
        a //= 3
        va += 1
    while b % 3 == 0:
        b //= 3
        vb += 1
    return va - vb


def test(R, left, right, M, base=3):
    h = max(0, -v3(R)) if base == 3 else 0
    while base**h * R * (right - left) <= 72:
        h += 1
    H = base**h * R
    ev = jumps(H, left, right, M, base)
    rank = rank2(ev.values())
    require(rank == M + 1, 'fixed refinement gives full local parity rank')
    # Independent exact evaluation of every jump for a small row prefix.
    small = jumps(H, left, right, 5, base)
    boundaries = [H * left] + sorted(small) + [H * right]
    for i, y in enumerate(boundaries[1:-1], 1):
        before = (boundaries[i - 1] + y) / 2
        after = (boundaries[i + 1] + y) / 2
        mask = sum(
            ((value(H, before, s, base) - value(H, after, s, base)) % 2) << s
            for s in range(6)
        )
        require(mask == small[y], 'jump list agrees with direct floor values')
    return dict(
        base=base,
        R=str(R),
        interval=[str(left), str(right)],
        h=h,
        H=str(H),
        order=M,
        jump_count=len(ev),
        rank=rank,
        unrefined_rank=rank2(jumps(R, left, right, M, base).values()),
    )
