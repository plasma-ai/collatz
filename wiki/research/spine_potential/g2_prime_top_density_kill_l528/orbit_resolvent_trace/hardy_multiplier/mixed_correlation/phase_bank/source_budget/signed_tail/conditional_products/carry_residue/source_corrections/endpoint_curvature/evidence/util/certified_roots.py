"""True-denominator quadrature with exact rational phase enclosures.

The mathematical error analysis is in L4847's proof. No transcendental
library value is used in the numerical grid. Binary64 rounding is covered
separately by the stated conservative allowance.
"""

from fractions import Fraction as Q
import math
import numpy as np


def atan_bounds(q, terms=60):
    x = Q(1, q)
    val = sum(((-1) ** j * x ** (2 * j + 1) / Q(2 * j + 1) for j in range(terms)), Q(0))
    nxt = x ** (2 * terms + 1) / Q(2 * terms + 1)
    return (val, val + nxt) if terms % 2 == 0 else (val - nxt, val)


def pi_bounds():
    lo5, hi5 = atan_bounds(5)
    lo239, hi239 = atan_bounds(239)
    lo = 16 * lo5 - 4 * hi239
    hi = 16 * hi5 - 4 * lo239
    scale = 2**100
    a = (lo * scale).numerator // (lo * scale).denominator
    b = (hi * scale).numerator // (hi * scale).denominator
    if a != b:
        raise AssertionError('pi enclosure too wide')
    return (Q(a, scale), Q(a + 1, scale))


def trig_bounds(x, sine, terms=20):
    parity = int(sine)
    val = sum(
        (
            (-1) ** j * x ** (2 * j + parity) / math.factorial(2 * j + parity)
            for j in range(terms)
        ),
        Q(0),
    )
    nxt = x ** (2 * terms + parity) / math.factorial(2 * terms + parity)
    return (val, val + nxt)


def roots(L):
    pi_lo, pi_hi = pi_bounds()
    base = []
    max_error = Q(0)
    for j in range(L // 4):
        if j == 0:
            base.append((1.0, 0.0))
            continue
        lo = 2 * j * pi_lo / L
        hi = 2 * j * pi_hi / L
        c_lo = trig_bounds(hi, False)[0]
        c_hi = trig_bounds(lo, False)[1]
        s_lo = trig_bounds(lo, True)[0]
        s_hi = trig_bounds(hi, True)[1]
        c = float((c_lo + c_hi) / 2)
        s = float((s_lo + s_hi) / 2)
        err = max(
            abs(Q(c) - c_lo), abs(Q(c) - c_hi), abs(Q(s) - s_lo), abs(Q(s) - s_hi)
        )
        max_error = max(max_error, err)
        if err > Q(1, 2**52):
            raise AssertionError('root table precision')
        base.append((c, s))
    rr = np.empty(L)
    ii = np.empty(L)
    for j in range(L):
        quadrant, k = divmod(j, L // 4)
        c, s = base[k]
        if quadrant == 0:
            rr[j], ii[j] = (c, s)
        elif quadrant == 1:
            rr[j], ii[j] = (-s, c)
        elif quadrant == 2:
            rr[j], ii[j] = (-c, -s)
        else:
            rr[j], ii[j] = (s, -c)
    return (rr, ii, max_error)


def exp_lower(x, terms=80):
    return sum((x**j / math.factorial(j) for j in range(terms)), Q(0))
