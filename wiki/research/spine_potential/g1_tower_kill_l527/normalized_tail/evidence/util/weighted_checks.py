from __future__ import annotations

from functools import reduce
from math import gcd

from .core import data, det, v2
from .harness import check
from .weighted import weighted


def ev(cs, x, mod=None):
    y = 0
    for c in reversed(cs):
        y = y * x + c
        if mod:
            y %= mod
    return y


def run():
    rows = []
    for f, step in [('h1', 1), ('h3', 3), ('irregular', 2)]:
        for n in (2, 3, 4, 5, 6, 8, 10, 12):
            d = [
                1 + j
                if f == 'h1'
                else 1 + (j + 2) // 3
                if f == 'h3'
                else 2 + j + (j.bit_count() % 2)
                for j in range(250)
            ]
            S, T, E = data(d, [1] * 249)
            r = weighted(S, T, E, [step * j for j in range(2 * n - 1)], n)
            r['family'] = f
            cs = [int(c) for c in r['coefficients']]
            matrix = lambda m: [
                [3 ** S[step * (i + j)] * m + E[step * (i + j)] for j in range(n)]
                for i in range(n)
            ]
            raw0 = det(matrix(0))
            g = raw0 // cs[0]
            check(g > 0 and g * cs[0] == raw0, 'recovered exact content')
            check(reduce(gcd, cs, 0) == 1, 'full primitive content')
            for m in (-1, n + 2):
                check(ev(cs, m) * g == det(matrix(m)), 'outside interpolation nodes')
            check(v2(g) == r['g2'], 'dyadic content')
            L = r['V'] + 1
            end = next(j for j, t in enumerate(T) if t >= L)
            mod = 2**L
            bank = (-E[end] * pow(3 ** S[end], -1, mod)) % mod
            check(
                ev(cs, bank, mod) == 2 ** r['V'], 'primitive exact compatible valuation'
            )
            check(sum(abs(x) for x in cs).bit_length() == r['H'], 'primitive norm')
            rows.append(r)
    return rows
