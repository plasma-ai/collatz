"""Exact author checks supporting parameter-polynomial bounds and controls."""

from __future__ import annotations

from fractions import Fraction as F
from math import isqrt

from . import parameter as pp

CHECKER = None


def check(label, value):
    if not CHECKER.check(label, bool(value)):
        raise ArithmeticError(label)


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def at(poly, x):
    return sum((c * x**j for j, c in enumerate(poly)), F(0))


def factor_checks():
    factor = [-256, 6561]
    for initial in ([3, -5, 2], [1, 7, -4], [0, 1], [6305, -6305]):
        p = list(initial)
        for _ in range(3):
            larger = multiply(p, factor)
            check('rational-root factor vanishes', at(larger, F(256, 6561)) == 0)
            check(
                'integer coefficient contraction',
                max(map(abs, larger)) >= 6305 * max(map(abs, p)),
            )
            p = larger


def counting_bounds():
    rows = []
    check('ordinary evaluation constant', 2188 * 6561 < 4096 * 6305)
    check('strict positive coefficient sign', 3**5 < 2**8)
    for d in (12, 24, 48, 96, 256, 1024):
        ell = 9 * d // 5 + 1
        n, m = d + 1, ell - d - 1
        r = n - m
        c = 17 * 6 ** isqrt(ell)
        a = 2 * n * c + 1
        b = a**4
        k = n * c * b
        check('pigeonhole exponent surplus', 4 * r > m)
        check('finite coefficient bound', max(pp.coefficients(ell)) <= c)
        check('exact pigeonhole count', (b + 1) ** n > (2 * n * c * b + 1) ** m)
        hbound = 4096 * k * 6561**d
        rows.append(
            {
                'D': d,
                'L': ell,
                'coefficient_bound_bits': k.bit_length(),
                'raw_margin_lower_bound': 8 * ell - hbound.bit_length(),
            }
        )
    return rows


def bank_identity():
    for precision in (128, 256, 512):
        modulus = 2**precision
        cs = pp.coefficients(precision // 8 + 1)
        hmod = 256 * pow(6561, -1, modulus) % modulus
        value = sum(c * pow(hmod, j, modulus) for j, c in enumerate(cs)) % modulus
        check(
            'sparse parameter series is nine times original bank',
            value == 9 * pp.pc.bank_mod(precision) % modulus,
        )


def digit_control():
    out = []
    h = F(256, 6561)
    for length in (2, 4, 8, 16):
        u = -2187
        total = F(0)
        for n in range(length):
            c = u % 256
            check('nonnegative bounded control digits', 0 <= c <= 255)
            total += c * h**n
            u = 6561 * ((u - c) // 256)
        check('exact carry telescoping', total + h**length * u == -2187)
        check('negative integer carry persists', u < 0)
        out.append(
            {
                'terms': length,
                'guaranteed_precision': 8 * length,
                'positive_real_partial_sum': total > 0,
            }
        )
    return out


def original_parameter():
    rows = []
    for kind in ('alternating', 'binary_recursive', 'varying_gaps'):
        depths = [
            4 * j + 5 + (j % 2 if kind == 'alternating' else j.bit_count() % 2)
            for j in range(12)
        ]
        gaps = [1 if kind != 'varying_gaps' else 1 + j % 4 for j in range(12)]
        s = t = gsum = 0
        direct = formal = F(0)
        for j, (d, g) in enumerate(zip(depths, gaps)):
            s += d
            direct += F((2**g - 1) * 2**t, 3 ** (s - depths[0]))
            formal += (2**g - 1) * 2**gsum * F(2, 3) ** (s - depths[0])
            check('original parameter clocks', t == s - depths[0] + gsum)
            if j + 1 < len(depths):
                t += g + depths[j + 1]
            gsum += g
        check('all tolls retained in original parameter', direct == formal)
        rows.append({'word': kind, 'terms': len(depths), 'identity': True})
    return rows


def bursts_and_cycles():
    d, odd_sum, anchor = 7, 7, 0
    rows = []
    for _ in range(3):
        nxt = d**3
        shallow = (3 * nxt - d - 2) // 6
        check('exact shallow-burst count', 6 * shallow == 3 * nxt - d - 2)
        odd_sum += 2 * shallow
        anchor += shallow
        before = F(anchor, odd_sum - 7)
        odd_sum += nxt
        anchor += 1
        after = F(anchor, odd_sum - 7)
        rows.append(
            {
                'deep_depth': str(nxt),
                'last_shallow_log_coefficient_over_degree': str(before),
                'deep_log_coefficient_over_degree': str(after),
            }
        )
        d = nxt
    for p, eta, depth, gap in ((3, 1, 1, 1), (3, -1, 2, 1), (5, 1, 2, 3)):
        rho = F(eta * (2**gap - 1), 2 ** (depth + gap) - p**depth)
        check('actual constant-bank control remains one', rho == 1)
    for t in (F(6, 5), F(3, 2), F(9, 5), F(19, 10)):
        check(
            'burst coefficient-growth bound fails throughout ratio range',
            -4 * t * t + 13 * t - 12 == -4 * (t - F(13, 8)) ** 2 - F(23, 16),
        )
    return rows
