#!/usr/bin/env python3
"""Rational logarithm and exponential bounds, and three elementary inputs.

The helpers bound log(x) by the positive atanh series with an explicit
remainder and exp(-x) by a positive Taylor polynomial.  The module-level
checks are inputs of Sections 2 and 4: 3^120 < 2^191, the Chernoff rate
above 1/512, and 2 sqrt(2) - 1 - sqrt(3) > 1/11.  Every decision uses
rational or integer arithmetic.
"""

from fractions import Fraction as Q
from util.require import require


def small_log_bounds(x: Q, terms: int = 20) -> tuple[Q, Q]:
    """Bounds for log(x), 1<=x<=2, by the positive atanh series."""
    require(1 <= x <= 2)
    z = (x - 1) / (x + 1)
    total = sum((2 * z**(2*j+1) / (2*j+1)
                 for j in range(terms)), Q(0))
    remainder = 2*z**(2*terms+1) / ((2*terms+1)*(1-z*z))
    return total, total + remainder


L2, U2 = small_log_bounds(Q(2))


def log_bounds(x: Q) -> tuple[Q, Q]:
    """Scale into [1,2] before applying the rational log series."""
    require(x > 0)
    if x < 1:
        lo, hi = log_bounds(1/x)
        return -hi, -lo
    power = 0
    while x > 2:
        x /= 2
        power += 1
    lo, hi = small_log_bounds(x)
    return lo + power*L2, hi + power*U2


L3, U3 = log_bounds(Q(3))
A0_LO = Q(4, 3)*L2


def exp_negative_upper(x: Q) -> Q:
    """An upper bound on exp(-x) using a positive Taylor polynomial."""
    require(x >= 0)
    if x >= 64*U2:
        return Q(1, 1 << 64)
    term = Q(1)
    total = Q(1)
    for k in range(1, 81):
        term *= x/k
        total += term
    return 1/total


# Elementary inputs to the adaptive entropy proof (Section 4).
require(3**120 < 2**191)

rate_lo = Q(191, 100)*log_bounds(Q(182, 191))[0] \
    - log_bounds(Q(91, 100))[1]
require(rate_lo > Q(1, 512))

# The real fractional moment is bounded by eleven.
sqrt2_lo = Q(14142, 10000)
sqrt3_hi = Q(17321, 10000)
require(sqrt2_lo**2 < 2 and sqrt3_hi**2 > 3)
require(2*sqrt2_lo-1-sqrt3_hi > Q(1, 11))
