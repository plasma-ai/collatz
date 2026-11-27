"""Finite rational certificate for log2(3), checked without a log theorem."""
from fractions import Fraction
from math import gcd

from .core import N0, check


def log_interval(d, bits):
    """Certified ln((d+1)/(d-1)) using the atanh series, d>=2.

    Every term is rounded down on the same binary grid. With M terms,
    the omitted tail has scaled size <1 and rounding error <M.
    """
    scale, terms = 1 << bits, (bits+4)//2
    total, power = 0, d
    for k in range(terms):
        total += (2*scale)//((2*k+1)*power)
        power *= d*d
    # After M terms power=d^(2M+1). Geometric tail with the first
    # denominator fixed bounds the whole omitted positive series.
    check(2*scale*d*d < (2*terms+1)*power*(d*d-1),
          'atanh tail is not below one grid unit')
    return total, total+terms+1


def verify(data):
    bits, clock_bits = data['interval_bits'], data['clock_bits']
    check((bits, clock_bits) == (8256, 4096), 'certificate range')
    L = 1 << clock_bits
    p0, q0 = int(data['p0']), int(data['q0'])
    two_lo, two_hi = log_interval(3, bits)
    three_lo, three_hi = log_interval(2, bits)
    lo, hi = Fraction(three_lo, two_hi), Fraction(three_hi, two_lo)
    check(Fraction(two_lo, 1 << bits) > Fraction(1,2), 'ln 2 > 1/2')
    check(gcd(p0, q0) == 1 and q0 > 2*L, 'reduced separating rational')
    error = max(abs(Fraction(p0,q0)-lo), abs(Fraction(p0,q0)-hi))
    check(error < Fraction(1,2*L*q0), 'certified approximation error')
    check(q0.bit_length() == 4100 and (8*L*q0).bit_length() == 8199,
          'explicit denominator and price threshold')
    check(N0 >= 8199, 'whole packet family clears price threshold')
    return True
