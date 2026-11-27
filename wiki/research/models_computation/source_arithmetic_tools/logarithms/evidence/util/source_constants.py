"""Rational certificates for the fixed-height two-log application and root credit."""
from fractions import Fraction as F
from math import factorial

from checks import require
from centered import v2


def logarithm(x, n=200):
    z = (x - 1) / (x + 1)
    require(0 < z < 1, 'positive convergent logarithm expansion')
    lower = 2 * sum((z**(2 * j + 1) / F(2 * j + 1) for j in range(n)), F(0))
    tail = 2 * z**(2 * n + 1) / ((2 * n + 1) * (1 - z * z))
    return lower, lower + tail


def exponential(x, n=200):
    lower = sum((x**j / factorial(j) for j in range(n + 1)), F(0))
    require(0 < x < n + 2, 'geometric upper bound for the exponential tail')
    tail = (x**(n + 1) / factorial(n + 1)) / (1 - x / F(n + 2))
    return lower, lower + tail


def main():
    l2, u2 = logarithm(F(2))
    l3, u3 = logarithm(F(3))
    l7, u7 = logarithm(F(7))
    l9, u9 = 2 * l3, 2 * u3
    le, ue = exponential(F(48, 5))
    clo, chi = 48 * l9 * l7 / u2**4, 48 * u9 * u7 / l2**4
    cutlo = l7 * (le / u2 - 1 / l9)
    cuthi = u7 * (ue / l2 - 1 / u9)
    require(F('889.071368651350') < clo < chi < F('889.071368651351'),
            'full twelve-decimal rational enclosure of the BL prefactor')
    require(F('41449.096579354153') < cutlo < cuthi < F('41449.096579354154'),
            'full rational branch-switch enclosure')
    require(88907 < 100 * clo < 100 * chi < 88908, 'integer constant-branch ceiling')
    require(3**25 > 2**38 and 115**100 * 244**75 < 243**75 * 2**688,
            'exact positive-slack conditional source-credit inequalities')
    for s in range(1, 501, 2):
        require(v2(9**s - 7) == 1 and v2(9**s + 7) == v2(81**s - 49) - 1,
                'same-exponent positive-unit factorization')
        require(v2(9**s + 7) <= 88907, 'finite calibration at the first 250 odd exponents')
    return dict(exact_constant_enclosures=True, fixed_exponents_checked=250,
                published_general_theorem_is_external=True)
