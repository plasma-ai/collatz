"""Fractional mixed-grid gauges, retaining one original bank and taking norms."""

from __future__ import annotations
from math import gcd, lcm
from flint import fmpq, fmpq_mat
from .core import bank, sequence, evalmod, vp


def normalized_poly(am, bm):
    determinant = am.det()
    if not determinant:
        raise ValueError('Exact evidence obligation failed: determinant')
    p = (-am.solve(bm)).charpoly() * determinant
    den = lcm(*(int(c.denominator) for c in p))
    p = [int(c * den) for c in p]
    co = gcd(*p)
    return [c // co for c in p]


def gauge(n, numerator, denominator, a=3, eta=1):
    A, B = sequence(a, eta, 10, 11 * (n - 1))
    nu = fmpq(a**10, 2**13)
    field_degree = denominator
    if not (denominator in (1, 2) and numerator != 0):
        raise ValueError(
            'Exact evidence obligation failed: denominator in (1, 2) and numerator != 0'
        )
    size = field_degree * n
    am = [[fmpq(0) for _ in range(size)] for _ in range(size)]
    bm = [[fmpq(0) for _ in range(size)] for _ in range(size)]
    for i in range(n):
        for j in range(n):
            k = numerator * i * j
            offset = B[i + 10 * j] / A[i + 10 * j]
            if denominator == 1:
                am[i][j] = nu**k
                bm[i][j] = am[i][j] * offset
            else:
                c = fmpq(a**5, 128) ** k * fmpq(2) ** (k // 2)
                u, v = (c, fmpq(0)) if k % 2 == 0 else (fmpq(0), c)
                for row, col, value in (
                    (i, j, u),
                    (i, j + n, 2 * v),
                    (i + n, j, v),
                    (i + n, j + n, u),
                ):
                    am[row][col] = value
                    bm[row][col] = value * offset
    p = normalized_poly(fmpq_mat(am), fmpq_mat(bm))
    H = sum((abs(c) for c in p)).bit_length()
    prec = 2 * H + 256
    val = evalmod(p, bank(a, eta, 10, prec), 1 << prec)
    if not val != 0:
        raise ValueError('Exact evidence obligation failed: val != 0')
    V = vp(val, 2)
    return dict(
        n=n,
        t=f'{numerator}/{denominator}',
        a=a,
        eta=eta,
        deg=len(p) - 1,
        V=V,
        H=H,
        margin=V - H,
    )
