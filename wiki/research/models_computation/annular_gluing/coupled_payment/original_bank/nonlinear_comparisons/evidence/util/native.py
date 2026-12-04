"""Exact native steps and binomial-tail coefficients."""

from fractions import Fraction
from math import comb


def step(y):
    r = y % 8
    return (9 * y + int(r == 7)) // 8 if r in (0, 7) else None


def orbit(y, cap=100):
    ys = [y]
    for _ in range(cap):
        z = step(y)
        if z is None:
            break
        ys.append(z)
        y = z
    return ys


def newton(ys):
    ds = []
    while ys:
        ds.append(ys[0])
        ys = [b - a for a, b in zip(ys, ys[1:])]
    return ds


def finite_diff_bound(order):
    out = []
    u = Fraction(8, 9)
    for k in range(1, order + 1):
        cs = [
            sum(
                Fraction((-1) ** (k - j) * comb(k, j), 9) * u ** (ell - j)
                for j in range(min(k, ell) + 1)
            )
            for ell in range(k)
        ]
        ck = sum(
            Fraction((-1) ** (k - j) * comb(k, j), 9) * u ** (k - j)
            for j in range(k + 1)
        )
        tail = ck / (1 - u)
        if sum(cs) + tail != 0:
            raise RuntimeError('binomial coefficients have zero total mass')
        maximum = sum(c for c in cs if c > 0) + max(tail, 0)
        out.append(dict(k=k, max_abs=str(maximum)))
    return out
