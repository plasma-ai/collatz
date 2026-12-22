from __future__ import annotations

from fractions import Fraction as F
from functools import cache

from profiles import M, assets, binomial, parity, table, validate

least = {
    (q, k): z
    for q, k, z in [
        map(int, r.split())
        for r in (assets / 'independent.txt').read_text().splitlines()
    ]
}
budget = {31: F('.0658'), 62: F('.00376')}


@cache
def allowed(h, q):
    if h == 31 and 1 <= q <= 12:
        j = (1, 1, 2, 3, 3, 5, 5, 6, 6, 7, 8, 10)[q - 1]
        return F(least[q, j])
    return 3 * (budget[h] * (1 << (h - 5)) * F(693, 1000) - 2) - F(5 * 3**q - 1, 2)


@cache
def radius(h, q):
    limit = allowed(h, q)
    r = -1
    for j in reversed(range(1, q + 1)):
        w = table()[q][j - 1]
        high = (F(3, 2) ** j - 1) * 2**w if w <= h else float('inf')
        if least.get((q, j), float('inf')) < 2**h:
            high = min(high, least[q, j])
        if high > limit:
            break
        r += 1
    return r


@cache
def constant(h, m, q):
    limit = allowed(h, q)
    if limit < 0:
        return 0
    v = M(m, q)
    for j in range(1, min(h, q - 1, 12) + 1):
        val = F(0)
        for t in range(2 * j, h + 1):
            if (F(3, 2) ** j - 1) * 2**t > limit:
                break
            val = max(val, F(2 * M(m, q - j) * M(t, j), parity(t, j)))
        v += val
    return int(3**q * v)


@cache
def column(h, m, q):
    if not q:
        return binomial(m)[: m + 1], 1, 1
    r = radius(h, q)
    peak = constant(h, m, q)
    if r < 0:
        return (0,) * (m + 1), 1, 1
    r = max(0, r)
    data = binomial(m)[r : r + m + 1]
    if not (0 <= peak <= 1 << m):
        raise ArithmeticError('0 <= peak <= 1 << m')
    return (
        tuple(peak if i < m and data[i + 1] <= peak else x for i, x in enumerate(data)),
        1,
        1,
    )


@cache
def charged(h, m, q):
    L = 1 << (h - 5)
    if q == 0:
        return binomial(m)[: m + 1], L, L + 1
    data, _, _ = column(h, m, q)
    span = 2 + (allowed(h, q) + F(5 * 3**q - 1, 2)) / 3
    if span < 0:
        if not (max(data) == 0):
            raise ArithmeticError('max(data) == 0')
        return data, 1, 1
    ratio = F(L, L + span)
    return data, ratio.numerator, ratio.denominator


def check():
    ends = set()
    for line in (assets / 'charged.txt').read_text().splitlines():
        row = tuple(map(int, line.split()))
        d, h, K, t, b, _, *a = row
        if not ((d == 62 and h == 31) or (d in (93, 115, 130, 160) and h == 62)):
            raise ArithmeticError(
                '(d==62 and h==31) or (d in (93,115,130,160) and h==62)'
            )
        if not (sum(a) >= 1 << 56 and sum(-(-x // (1 << 26)) for x in a) <= 1 << 32):
            raise ArithmeticError(
                'sum(a)>=1<<56 and sum(-(-x//(1<<26)) for x in a)<=1<<32'
            )
        if not (all(not x or not q or radius(h, q) >= 0 for q, x in enumerate(a))):
            raise ArithmeticError(
                'all(not x or not q or radius(h,q)>=0 for q,x in enumerate(a))'
            )
        if not (validate(row, charged) is None):
            raise ArithmeticError('validate(row,charged) is None')
        ends.add(d)
    if not (len(ends) == 5):
        raise ArithmeticError('len(ends)==5')
