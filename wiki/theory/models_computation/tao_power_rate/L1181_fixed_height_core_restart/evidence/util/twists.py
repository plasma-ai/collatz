"""Finite all-twist certificates for growing actual quotient cores.

The bound is the coefficient l1 norm through height 4*r, plus its exact
negative-binomial tail. No size grid or local optimizer is used. The source
uses the integer phase enclosure proved for enclosures.py.
"""
from __future__ import annotations

import math
import time
from fractions import Fraction

from .checks import require
from .enclosures import FixedPhases
from .fibers import compositions, family, offset


def forward_coefficients(u, n, T, precision):
    engine = FixedPhases(precision)
    S, R = (engine.scale, engine.phase_error)
    require(2 * n * R <= S, '2 * n * R <= S')
    current = [(0, 0)] * (T + 1)
    current[0] = (S, 0)
    modulus = 3**n
    for i in range(n):
        phases = [(0, 0)] * (T + 1)
        residue = u * pow(2, -T, modulus) % modulus
        for s in range(T, i, -1):
            if (T - s) % engine.block == 0:
                centered = residue if 2 * residue <= modulus else residue - modulus
                pr, pi = engine.root(centered, modulus)
            else:
                pr, pi = engine.square(pr, pi)
            phases[s] = (pr, pi)
            residue = 2 * residue % modulus
        following = [(0, 0)] * (T + 1)
        vr, vi = (0, 0)
        for s in range(i + 1, T + 1):
            cr, ci = current[s - 1]
            vr, vi = ((vr + cr) // 2, (vi + ci) // 2)
            pr, pi = phases[s]
            following[s] = ((pr * vr - pi * vi) // S, (pi * vr + pr * vi) // S)
        current = following
        modulus //= 3
    error_units = 2 * n * (R + 8 * T)
    return (current, error_units, engine)


def all_twist_bound(M, r):
    u = family(M)['u']
    T, precision = (4 * r, max(192, r + 192))
    start = time.monotonic()
    coefficients, error, engine = forward_coefficients(u, r, T, precision)
    magnitude_sum = 0
    for real, imag in coefficients[r:]:
        radicand = real * real + imag * imag
        radius = math.isqrt(radicand)
        magnitude_sum += radius + (radius * radius < radicand)
    partial = Fraction(magnitude_sum + error, engine.scale)
    tail = Fraction(sum((math.comb(T, j) for j in range(r))), 1 << T)
    upper = partial + tail
    require(upper < Fraction(1, 1 << r // 8), 'upper < Fraction(1, 1 << r // 8)')
    return dict(
        M=M,
        r=r,
        core_bits=u.bit_length(),
        truncation_height=T,
        precision=precision,
        coefficient_upper_display=float(partial),
        exact_tail_numerator=str(tail.numerator),
        exact_tail_denominator=str(tail.denominator),
        tail_display=float(tail),
        certified_upper_display=float(upper),
        certified_upper_numerator=str(upper.numerator),
        certified_upper_denominator=str(upper.denominator),
        certified_inequality='sup_tau |Phi_r(u_M,tau)| < 2^(-floor(r/8))',
        seconds=time.monotonic() - start,
    )


def direct_word_checks():
    """Compare the certified recurrence with direct word phases, in integers."""
    checks, words = (0, 0)
    for n in range(1, 7):
        q, T = (3**n, 12)
        for u in (1, 5, 7, q - 2):
            values, error, engine = forward_coefficients(u, n, T, 224)
            for h in range(n, T + 1):
                sr, si = (0, 0)
                for word in compositions(h, n):
                    residue = u * offset(word, q) % q
                    centered = residue if 2 * residue <= q else residue - q
                    ar, ai = engine.root(centered, q)
                    sr, si = (sr + ar, si + ai)
                    words += 1
                sr, si = (sr // (1 << h), si // (1 << h))
                vr, vi = values[h]
                allowance = error + engine.root_error + 2
                require(
                    (sr - vr) ** 2 + (si - vi) ** 2 <= allowance**2,
                    '(sr - vr) ** 2 + (si - vi) ** 2 <= allowance ** 2',
                )
                checks += 1
    return dict(
        integer_coefficient_enclosure_comparisons=checks,
        directly_enumerated_words=words,
    )
