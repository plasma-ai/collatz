"""Couple the two phase values before clearing integer form heights.

For m>=n, the coefficient cancellation becomes a polynomial with prescribed
roots. One remaining degree of freedom imposes P2(x)=v P1(x) exactly.
This is a finite test, not an asymptotic height estimate.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, lcm

from codes.util.positive import seed_residue

from .common import require

q = F(2, 3)
Q = q**4
u = 2048 * q**20
x = u * u * q
v = q * u


def ev(poly):
    ans = F(0)
    for c in reversed(poly):
        ans = c + x * ans
    return ans


def split(poly, n):
    require(len(poly) == 2 * n + 2, 'coupled_forms: len(poly) == 2 * n + 2')
    p1 = [poly[2 * n - 2 * j] * q ** (-2 * j * (j + 1)) for j in range(n + 1)]
    p2 = [poly[2 * n + 1 - 2 * j] * q ** (-2 * j * j) for j in range(n + 1)]
    return (p1, p2)


def construct(n, m):
    require(m >= n >= 1, 'coupled_forms: m >= n >= 1')
    root = [F(1)]
    for t in range(m + 1, m + 2 * n + 1):
        r = q ** (2 * t)
        pp = [F(0)] * (len(root) + 1)
        for j, c in enumerate(root):
            pp[j] -= r * c
            pp[j + 1] += c
        root = pp
    a1, a2 = split([F(0)] + root, n)
    b1, b2 = split(root + [F(0)], n)
    da, db = (ev(a2) - v * ev(a1), ev(b2) - v * ev(b1))
    p1 = [db * a - da * b for a, b in zip(a1, b1)]
    p2 = [db * a - da * b for a, b in zip(a2, b2)]
    f = [Q ** (t * (t - 1) // 2) for t in range(m + 2 * n + 2)]
    g = [ft * q ** (2 * t) for t, ft in enumerate(f)]

    def coefficient(t):
        return sum(
            (p1[j] * f[t - j] + p2[j] * g[t - j] for j in range(min(n, t) + 1)), F(0)
        )

    p0 = [-coefficient(t) for t in range(m + 1)]
    require(
        all(coefficient(t) == 0 for t in range(m + 1, m + 2 * n + 1)),
        'coupled_forms: all((coefficient(t) == 0 for t in range(m + 1, m + 2 * n + 1)))',
    )
    A, B = (ev(p1), -ev(p0))
    require(ev(p2) == v * A, 'coupled_forms: ev(p2) == v * A')
    require(A, 'coupled_forms: A')
    den = lcm(A.denominator, B.denominator)
    aa, bb = (int(den * A), int(den * B))
    common = gcd(aa, bb)
    aa, bb = (aa // common, bb // common)
    if aa < 0:
        aa, bb = (-aa, -bb)
    bits = (abs(aa) + abs(bb)).bit_length()
    precision = 2 * bits + 256
    rem = (aa * seed_residue(precision) - bb) % 2**precision
    require(rem, 'coupled_forms: rem')
    val = (rem & -rem).bit_length() - 1
    return {
        'n': n,
        'm': m,
        'vanishing_order': m + 2 * n + 1,
        'sum_height': bits,
        'v2_remainder': val,
        'margin': val - bits,
        'positive': aa > 0 and bb >= 0,
        'A': str(aa),
        'B': str(bb),
    }


def run_suite():
    return [
        construct(n, ratio * n)
        for ratio in (1, 2, 3, 4)
        for n in (1, 2, 3, 4, 6, 8, 12, 16, 24)
    ]
