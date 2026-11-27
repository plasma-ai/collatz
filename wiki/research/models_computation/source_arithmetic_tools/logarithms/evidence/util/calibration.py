"""Exact rational certificate for the bounded two-log application."""
from fractions import Fraction as F
from math import gcd
from checks import require


def log_interval(x, terms=120):
    z = (F(x) - 1) / (F(x) + 1)
    require(0 < z < 1, 'positive convergent logarithm series')
    power, total = z, F(0)
    for i in range(terms):
        total += power / (2 * i + 1)
        power *= z * z
    return 2 * total, 2 * total + 2 * power / ((2 * terms + 1) * (1 - z * z))


def main():
    l2, u2 = log_interval(2)
    lh, uh = log_interval(F(3, 2))
    lo, hi = 1 + lh / u2, 1 + uh / l2
    p, q, K = 8573543875303, 5409303924479, 10**12
    require(gcd(p, q) == 1 and q > K, 'exact rational approximant domain')
    require(K * max(abs(lo - F(p, q)), abs(hi - F(p, q))) < F(1, 2 * q),
            'intermediate-range separation certificate')
    require(F(1, 2**45) < F(1, 4 * q), 'large end of the rational range')
    require(F(1, 2) < l2 < u2 < 1, 'coarse logarithm bounds')
    require(387072 * 27 * 22 * 2 * 2 == 919683072 < 10**9,
            'printed Theorem 2.1 coarse constant product')
    require(2 * K < 2**41 and F(K - 1, 2) > 42 * 10**9,
            'large-exponent endpoint dominates the logarithmic loss')
    require(F(1, 2) - F(10**9, K) > 0, 'large-exponent monotonicity')
    for k in range(2, 46):
        power3 = 3**k
        A = power3.bit_length()
        require(2**(A - 1) < power3 < 2**A, 'least conductor exponent')
        require(2**A - power3 > 2**(A - k), 'small exact conductor gap')
    return dict(p=p, q=q, K=K, theta_lower=str(lo), theta_upper=str(hi),
                small_cases=44, constant_product=919683072,
                scope='Application of published Matveev Theorem 2.1; its general proof is an external premise.')
