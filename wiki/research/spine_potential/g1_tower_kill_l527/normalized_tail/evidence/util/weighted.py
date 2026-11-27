from __future__ import annotations

from fractions import Fraction
from functools import reduce
from math import factorial, gcd

from .core import det, v2


def polynomial(values):
    delta = values[:]
    newton = []
    while delta:
        newton.append(delta[0])
        delta = [delta[i + 1] - delta[i] for i in range(len(delta) - 1)]
    ans = [Fraction(0)] * len(values)
    base = [1]
    for k, c in enumerate(newton):
        for i, b in enumerate(base):
            ans[i] += Fraction(c * b, factorial(k))
        nb = [0] * (len(base) + 1)
        for i, b in enumerate(base):
            nb[i] -= k * b
            nb[i + 1] += b
        base = nb
    if any(c.denominator != 1 for c in ans):
        raise ArithmeticError('nonintegral polynomial')
    return [int(c) for c in ans]


def weighted(S, T, E, idx, n):
    vals = []
    for M in range(n + 1):
        vals.append(
            det(
                [
                    [3 ** S[idx[i + j]] * M + E[idx[i + j]] for j in range(n)]
                    for i in range(n)
                ]
            )
        )
    cs = polynomial(vals)
    g = reduce(gcd, cs, 0)
    cs = [x // g for x in cs]
    V = n * T[idx[n - 1]] - v2(g)
    H = sum(abs(c) for c in cs).bit_length()
    return {
        'n': n,
        'V': V,
        'H': H,
        'degree': max(i for i, c in enumerate(cs) if c),
        'margin': V - H,
        'g2': v2(g),
        'content_bits': g.bit_length(),
        'coefficients': [str(c) for c in cs],
    }
