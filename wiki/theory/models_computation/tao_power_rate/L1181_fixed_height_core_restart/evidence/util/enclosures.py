"""Certified finite fixed-height upper bounds for the actual quotient cores.

All arithmetic contributing to the bound is integer arithmetic. Complex
numbers use scale 2**precision. Taylor, phase-squaring, and recurrence errors
are bounded explicitly. Decimal displays and logarithms are presentation only.
This proves finite inequalities, not a bound uniform in M.
"""
from __future__ import annotations

import math
import time
from fractions import Fraction

from .checks import require
from .fibers import family


def atan_reciprocal_floor_sum(d, scale):
    """An integer approximation and a rigorously bounded error in scale units."""
    power, d2, j, value = (d, d * d, 0, 0)
    while True:
        term = scale // ((2 * j + 1) * power)
        if not term:
            return (value, j + 1)
        value += term if j % 2 == 0 else -term
        power *= d2
        j += 1


class FixedPhases:
    """Uniform root-of-unity enclosure using a fixed dyadic scale."""

    def __init__(self, precision, block=16):
        self.precision = precision
        self.scale = 1 << precision
        self.block = block
        guard = 32
        finer = self.scale << guard
        a, ea = atan_reciprocal_floor_sum(5, finer)
        b, eb = atan_reciprocal_floor_sum(239, finer)
        self.pi_fine = 16 * a - 4 * b
        self.pi_error_fine = 16 * ea + 4 * eb
        self.guard = guard
        self.angle_error = (self.pi_error_fine + (1 << guard) - 1) // (1 << guard) + 1
        N, factorial, power = (0, 1, 4)
        while 81 * power * self.scale >= factorial:
            N += 1
            factorial *= N + 1
            power *= 4
        self.terms = N
        self.root_error = 81 * N + 1 + self.angle_error
        self.phase_error = 3 ** (block - 1) * (self.root_error + 1) - 1
        require(self.phase_error < self.scale, 'self.phase_error < self.scale')

    def root(self, centered, modulus):
        S = self.scale
        require(abs(2 * centered) <= modulus, 'abs(2 * centered) <= modulus')
        x = 2 * self.pi_fine * centered // (modulus * (1 << self.guard))
        require(abs(x) <= 4 * S, 'abs(x) <= 4 * S')
        term, real, imag = (S, S, 0)
        for j in range(1, self.terms + 1):
            term = term * x // (S * j)
            if j % 4 == 0:
                real += term
            elif j % 4 == 1:
                imag -= term
            elif j % 4 == 2:
                real -= term
            else:
                imag += term
        return (real, imag)

    def square(self, real, imag):
        S = self.scale
        return ((real * real - imag * imag) // S, 2 * real * imag // S)


def column_certified(u, h, max_r, precision):
    engine = FixedPhases(precision)
    S, R = (engine.scale, engine.phase_error)
    require(2 * max_r * R <= S, '2 * max_r * R <= S')
    current = [(0, 0)] * (h + 1)
    current[0] = (S, 0)
    answer = [(0, 0)]
    modulus = 1
    for i in range(max_r):
        modulus *= 3
        residue = u * pow(2, i - h, modulus) % modulus
        following = [(0, 0)] * (h + 1)
        vr, vi = (0, 0)
        for s in range(i, h):
            if (s - i) % engine.block == 0:
                centered = residue if 2 * residue <= modulus else residue - modulus
                pr, pi = engine.root(centered, modulus)
            else:
                pr, pi = engine.square(pr, pi)
            cr, ci = current[s]
            vr, vi = (
                (vr * S + pr * cr - pi * ci) // (2 * S),
                (vi * S + pr * ci + pi * cr) // (2 * S),
            )
            following[s + 1] = (vr, vi)
            residue = 2 * residue % modulus
        answer.append(following[h])
        current = following
    return (answer, engine)


def finite_bound(M, delta=Fraction(3, 100)):
    values = family(M)
    L, H, k, h, u = (values[x] for x in ('L', 'H', 'k', 'h', 'u'))
    center = Fraction(L) - Fraction(k * (L - 1), H - 1)
    low = max(1, math.ceil(center - delta * L))
    high = min(L, h, math.floor(center + delta * L))
    precision = max(192, h // 2 + 256)
    start = time.monotonic()
    column, engine = column_certified(u, h, high, precision)
    largest = Fraction(0)
    best_r = None
    rows = []
    for r in range(low, high + 1):
        real, imag = column[r]
        radicand = real * real + imag * imag
        radius = math.isqrt(radicand)
        if radius * radius < radicand:
            radius += 1
        error_units = 2 * r * (engine.phase_error + 4 * h)
        upper = Fraction(
            (radius + error_units) * (1 << h), engine.scale * math.comb(h - 1, r - 1)
        )
        passes = upper < Fraction(1, 1 << L // 4)
        rows.append(
            dict(
                r=r,
                upper_numerator=str(upper.numerator),
                upper_denominator=str(upper.denominator),
                upper_display=float(upper),
                below_2_to_minus_floor_L4=passes,
            )
        )
        if upper > largest:
            largest, best_r = (upper, r)
    require(
        all((row['below_2_to_minus_floor_L4'] for row in rows)),
        "all((row['below_2_to_minus_floor_L4'] for row in rows))",
    )
    return dict(
        M=M,
        L=L,
        H=H,
        k=k,
        h=h,
        core_bits=u.bit_length(),
        depth_center=float(center),
        depth_band=[low, high],
        precision=precision,
        taylor_terms=engine.terms,
        phase_error_units=engine.phase_error,
        maximizing_r=best_r,
        certified_upper_numerator=str(largest.numerator),
        certified_upper_denominator=str(largest.denominator),
        certified_upper_display=float(largest),
        certified_inequality='max_band |f_(r,h)(u_M)| < 2^(-floor(L/4))',
        seconds=time.monotonic() - start,
        rows=rows,
    )
