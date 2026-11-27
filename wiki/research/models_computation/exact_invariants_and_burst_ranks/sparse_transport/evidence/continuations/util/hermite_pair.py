"""Two-point type-I forms, then elimination to the actual two-phase target.

Exact rational coefficient cancellation through order 3n+1. Adjacent forms
are combined to eliminate the second T value and produce an integer AH-B.
The valuation of AH-B is certified by a nonzero exact binary residue.
This tests degrees 0..12, not an asymptotic height claim.
"""

from __future__ import annotations

import time
from fractions import Fraction as F
from math import gcd, lcm

from codes.util.positive import seed_residue
from flint import fmpq, fmpq_mat

from .common import require

q = F(2, 3)
Q = q**4
u = 2048 * q**20
x = u * u * q
v = q * u


def fq(f):
    return fmpq(f.numerator, f.denominator)


def fp(f):
    return F(int(f.p), int(f.q))


def coefficients(n, m=None):
    if m is None:
        m = n
    stop = m + 2 * n + 2
    f = [Q ** (i * (i - 1) // 2) for i in range(stop)]
    g = [f[i] * q ** (2 * i) for i in range(stop)]
    mat = fmpq_mat(
        [
            [fq(f[t - j]) if t >= j else fmpq(0) for j in range(n + 1)]
            + [fq(g[t - j]) if t >= j else fmpq(0) for j in range(n + 1)]
            for t in range(m + 1, stop)
        ]
    )
    rr, rank = mat.rref()
    pivots = []
    for row in range(rank):
        pivots.append(next(j for j in range(2 * n + 2) if rr[row, j]))
    free = [j for j in range(2 * n + 2) if j not in pivots]
    require(len(free) == 1, 'hermite_pair: len(free) == 1')
    sol = [F(0)] * (2 * n + 2)
    sol[free[0]] = F(1)
    for row, j in enumerate(pivots):
        sol[j] = -fp(rr[row, free[0]])
    p1, p2 = (sol[: n + 1], sol[n + 1 :])

    def coeff(t):
        return sum(
            (p1[j] * f[t - j] + p2[j] * g[t - j] for j in range(min(n, t) + 1)), F(0)
        )

    p0 = [-coeff(t) for t in range(m + 1)]
    require(
        all(coeff(t) == 0 for t in range(m + 1, stop)),
        'hermite_pair: all((coeff(t) == 0 for t in range(m + 1, stop)))',
    )
    evals = [sum((p[j] * x**j for j in range(len(p))), F(0)) for p in (p0, p1, p2)]
    return ({'n': n, 'm': m, 'rank': rank, 'first_unforced_degree': stop}, evals)


def primitive(a, b):
    d = lcm(a.denominator, b.denominator)
    aa, bb = (int(d * a), int(d * b))
    g = gcd(aa, bb)
    require(g, 'hermite_pair: g')
    aa, bb = (aa // g, bb // g)
    if aa < 0:
        aa, bb = (-aa, -bb)
    return (aa, bb)


def valuation(n):
    require(n, 'hermite_pair: n')
    return (n & -n).bit_length() - 1


def grid(kind):
    if kind == 'large':
        ratios = list(map(F, [1, 2, 3, 4, 5, 6, 8]))
        sizes = [3, 6, 9, 12]
    else:
        ratios = list(map(F, ['0', '1/4', '1/2', '3/4', '1']))
        sizes = [6, 12, 18, 24]
    rows = []
    for c in ratios:
        for n in sizes:
            m, m2 = (int(c * n), int(c * (n + 1)))
            _, (p0, p1, p2) = coefficients(n, m)
            _, (s0, s1, s2) = coefficients(n + 1, m2)
            d1, d2 = (p2 - v * p1, s2 - v * s1)
            A, B = primitive(d2 * p1 - d1 * s1, d1 * s0 - d2 * p0)
            bits = max(abs(A).bit_length(), abs(B).bit_length())
            precision = 2 * bits + 256
            residue = (A * seed_residue(precision) - B) % 2**precision
            require(residue, 'hermite_pair: residue')
            val = valuation(residue)
            row = {
                'c': str(c),
                'n': n,
                'm': m,
                'second_m': m2,
                'height': bits,
                'valuation': val,
                'margin': val - bits,
                'positive': A > 0 and B >= 0,
            }
            rows.append(row)
    return rows


def run_suite():
    evaluated = []
    summaries = []
    for n in range(13):
        start = time.monotonic()
        info, e = coefficients(n)
        evaluated.append(e)
        info['seconds'] = round(time.monotonic() - start, 3)
        summaries.append(info)
    rows = []
    for n in range(12):
        p0, p1, p2 = evaluated[n]
        s0, s1, s2 = evaluated[n + 1]
        d1, d2 = (p2 - v * p1, s2 - v * s1)
        a = d2 * p1 - d1 * s1
        b = d1 * s0 - d2 * p0
        require(a == p1 * s2 - p2 * s1, 'hermite_pair: a == p1 * s2 - p2 * s1')
        require(d2 * p2 - d1 * s2 == v * a, 'hermite_pair: d2 * p2 - d1 * s2 == v * a')
        A, B = primitive(a, b)
        bits = max(abs(A).bit_length(), abs(B).bit_length())
        precision = 2 * bits + 256
        residue = (A * seed_residue(precision) - B) % 2**precision
        require(residue, 'hermite_pair: residue')
        val = valuation(residue)
        row = {
            'degrees': [n, n + 1],
            'A_positive': A > 0,
            'B_nonnegative': B >= 0,
            'height_bits': bits,
            'sum_height_bits': (abs(A) + abs(B)).bit_length(),
            'certified_remainder_v2': val,
            'precision': precision,
            'margin': val - bits,
            'A': str(A),
            'B': str(B),
        }
        rows.append(row)
    return {'form_construction': summaries, 'eliminated_forms': rows}
