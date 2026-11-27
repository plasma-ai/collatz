"""Exact inventories, controls, and finite bounds for the diagonal construction.

Integer and rational equalities are exact. Fractional-power evaluations are
explicitly diagnostics. The finite identities do not prove the supplier.
"""
from collections import Counter
from fractions import Fraction
from math import comb
import json
from progression import walk, window, v3

def inventory(m, n):
    starts = Counter()
    transported = Counter()
    x, t, o = (m, 0, 0)
    for _ in range(n):
        starts[x, t, o] += 1
        y, h, b = window(x)
        transported[y, t + h, o + b] += 1
        x, t, o = (y, t + h, o + b)
    delta = transported.copy()
    delta.subtract(starts)
    expected = Counter({(x, t, o): 1})
    expected.subtract({(m, 0, 0): 1})
    if not {k: v for k, v in delta.items() if v} == {k: v for k, v in expected.items() if v}:
        raise AssertionError('Failed obligation: {k: v for k, v in delta.items() if v} == {k: v for k, v in expected.items() if v}')
    y, oo, _ = walk(m, t)
    if not (y, oo) == (x, o):
        raise AssertionError('Failed obligation: (y, oo) == (x, o)')
    if not Fraction(3 ** o, 2 ** t) * m <= x:
        raise AssertionError('Failed obligation: Fraction(3 ** o, 2 ** t) * m <= x')

def check():
    sources = list(range(1, 257)) + [2047, 81809, 63728127, 2 ** 30 - 1, 2 ** 55 - 1]
    horizons = (0, 1, 2, 4, 8, 16, 32)
    for m in sources:
        for n in horizons:
            inventory(m, n)
    if not walk(81809, 16)[:2] == (8191, 8):
        raise AssertionError('Failed obligation: walk(81809, 16)[:2] == (8191, 8)')
    if not walk(8191, 12)[:2] == (1062881, 12):
        raise AssertionError('Failed obligation: walk(8191, 12)[:2] == (1062881, 12)')
    if not all((3 ** 12 * 2 ** 12 >= 3 ** o * 2 ** 12 for o in range(13))):
        raise AssertionError('Failed obligation: all((3 ** 12 * 2 ** 12 >= 3 ** o * 2 ** 12 for o in range(13)))')
    if not (comb(12, 0) > 0 and 3 ** 0 < 3 ** 12):
        raise AssertionError('Failed obligation: comb(12, 0) > 0 and 3 ** 0 < 3 ** 12')
    for K in range(1, 65):
        if not window(1 << K) == (1, K, 0):
            raise AssertionError('Failed obligation: window(1 << K) == (1, K, 0)')
    if not (window(1) == (2, 1, 1) and window(2) == (1, 1, 0)):
        raise AssertionError('Failed obligation: window(1) == (2, 1, 1) and window(2) == (1, 1, 0)')
    x = 10
    o = 0
    for _ in range(3):
        odd = x & 1
        o += odd
        x = (3 * x - 1) // 2 if odd else x // 2
    if not ((x, o) == (10, 2) and Fraction(3 ** o, 8) == Fraction(9, 8) > 1):
        raise AssertionError('Failed obligation: (x, o) == (10, 2) and Fraction(3 ** o, 8) == Fraction(9, 8) > 1')
    rows = []
    for K in (4, 8, 16, 32, 64, 128):
        m = (1 << K + 1) - 1
        y, h, o = window(m)
        if not (y, h, o) == (2 * 3 ** K - 1, K, K):
            raise AssertionError('Failed obligation: (y, h, o) == (2 * 3 ** K - 1, K, K)')
        if not v3(m + 1) == 0:
            raise AssertionError('Failed obligation: v3(m + 1) == 0')
        rows.append(dict(K=K, source=m, endpoint=y, multiplier=str(Fraction(3 ** K, 2 ** K))))
    print(json.dumps(dict(check='exact_new_diagonal_inventory', cases=len(sources) * len(horizons), controls=rows, progression_witness=[81809, 8191, 1062881], unweighted_occupation_counterexamples='all powers of two', native_minus='10 -> 5 -> 7 -> 10, multiplier 9/8')))
if __name__ == '__main__':
    check()
