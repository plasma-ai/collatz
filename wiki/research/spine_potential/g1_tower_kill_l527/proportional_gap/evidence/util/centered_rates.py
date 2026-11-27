"""Exact sign certificate for the centered construction's sufficient rate.

This is a bound on a proved LOWER estimate, never an upper bound on the
actual primitive margin. No content maximality is assumed.
"""

from __future__ import annotations

import sympy as s

c = s.Symbol('c')
R = s.Rational
N = c * c - 11 * c + R(121, 3)


def expressions(point):
    T = R(299, 240) - R(13, 40) * c
    if point > R(1, 2):
        T -= R(13, 630) * (c - R(1, 2)) ** 3
    if point > 11:
        T = -R(13, 20) * N
    if point < 1:
        b = 1 - c
        Q = (b * b + 9 * b + 27) / 42 - b**3 / 189
    elif point < 10:
        Q = (10 - c) ** 3 / 1134
    else:
        Q = s.Integer(0)
    B = Q + R(5, 27) - N / 2
    U = s.expand(T + R(13, 20) * N + R(19, 12) * B)
    return (T, Q, B, U)


def bernstein(f, lo, hi):
    t = s.Symbol('t')
    poly = s.Poly(s.expand(f.subs(c, lo + (hi - lo) * t)), t)
    degree = poly.degree()
    coeff = [poly.nth(j) for j in range(degree + 1)]
    return [
        sum((coeff[j] * s.binomial(k, j) / s.binomial(degree, j) for j in range(k + 1)))
        for k in range(degree + 1)
    ]
