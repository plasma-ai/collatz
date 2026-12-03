#!/usr/bin/env python3
"""Exact helpers of the fixed-length startup certificate (Section 8).

Ceiling division, the valuation half-width w(z), an upward-rounded square
root and the rational majorant of the central-valuation rejection tail.
All arithmetic uses integers or Fraction.
"""

from fractions import Fraction as F
from math import isqrt


E_SCALE = 1 << 256
SQRT_SCALE = 1 << 80


def ceil_div(a, b):
    return (a + b - 1) // b


def width(delta):
    n = 16 * delta * (delta - 1).bit_length()
    r = isqrt(n)
    return r + (r*r < n)


def sqrt_upper(x):
    n = ceil_div(x.numerator * SQRT_SCALE**2, x.denominator)
    r = isqrt(n)
    return F(r + (r*r < n), SQRT_SCALE)


def physical_tail(delta):
    # Chernoff: epsilon <=2 exp[-W^2/(12 delta)].
    # ln2<7/10 converts this to the following rational majorant.
    bits = (delta-1).bit_length()
    b = 40*bits//21
    return F(2, 1 << b)
