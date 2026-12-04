"""Actual non-record ancestors pay the full odd-input own-slack term."""
from fractions import Fraction as F
from collections import defaultdict
from .allocation_lp import build as charged_build

def extra_terms(x, z, Y):
    stack = [(x, 0, 0, 0, (x,))]
    seen = set()
    rows = []
    while stack:
        y, o, m, b, path = stack.pop()
        if y > Y or y in seen:
            continue
        seen.add(y)
        if not (1 << m) * x == 3 ** o * y + b:
            raise ValueError('exact mathematical obligation failed')
        fpath = path[::-1]
        peak, records = (y, [])
        for u in fpath[1:]:
            if u > peak:
                peak = u
                records.append(u)
        if peak >= z:
            rows.append((y, tuple(records), F(9, 4) * F(3 ** (2 * o), 1 << 2 * m)))
        if 2 * y <= Y:
            stack.append((2 * y, o, m + 1, 2 * b, path + (2 * y,)))
        if y % 3 == 2:
            u = (2 * y - 1) // 3
            stack.append((u, o + 1, m + 1, 3 ** o + 2 * b, path + (u,)))
    k = 0
    while (1 << k) * x <= Y:
        k += 1
    if not (1 << k) * x >= z:
        raise ValueError('exact mathematical obligation failed')
    return (rows, F(9, 4) * F(4, 3) * F(1, 4 ** k))

def build(N):
    variables, rows, records = charged_build(N)
    positions = {(y, r): i for i, (y, r, p) in enumerate(variables)}
    amended = []
    for coeff, constant, z in rows:
        coeff = defaultdict(F, coeff)
        slack = 1 - F(2 * z - 1, 2 * z) ** 6
        terms, tail = extra_terms((2 * z - 1) // 3, z, 64 * z)
        constant -= slack * tail
        for y, old_records, mass in terms:
            prior = [r for r in old_records if (y, r) in positions]
            if prior:
                coeff[positions[y, prior[-1]]] -= slack * mass
            else:
                constant -= slack * mass
        amended.append((dict(coeff), constant, z))
    return (variables, amended, records)
