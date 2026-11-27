"""Unequal-degree forms with every denominator and primitive gcd retained."""
from fractions import Fraction as F
from checks import require
from core import binomial_q, convolution, evaluate, first_remainder_value, primitive_pair, v2

def one(mult, a, b, m, n):
    require(m >= n >= 1, 'm >= n >= 1')
    q = F(8, mult * mult) ** a
    z = F(16, mult ** 3) * F(8, mult * mult) ** b
    Q = [(-1) ** k * binomial_q(n, k, q) * q ** (k * m) for k in range(n + 1)]
    coeff = [q ** (j * (j - 1) // 2) for j in range(m + n + 8)]
    P = [convolution(Q, coeff, j) for j in range(m + 1)]
    require(all((convolution(Q, coeff, j) == 0 for j in range(m + 1, m + n + 1))), 'all((convolution(Q, coeff, j) == 0 for j in range(m + 1, m + n + 1)))')
    E = a * (m * (m - 1) + n * (n + 1)) + (2 * b + 3) * m
    clear = mult ** E
    require((clear * evaluate(P, z)).denominator == 1, '(clear * evaluate(P, z)).denominator == 1')
    require((clear * evaluate(Q, z)).denominator == 1, '(clear * evaluate(Q, z)).denominator == 1')
    A, B, primitive_clear = primitive_pair(P, Q, z)
    V = 3 * a * m * (m + 2 * n + 1) // 2 + (3 * b + 4) * (m + n + 1)
    require(v2(primitive_clear) == 0 and B % 2, 'v2(primitive_clear) == 0 and B % 2')
    actual = first_remainder_value(A, B, coeff, z)
    require(actual == V, 'actual == V')
    height = max(abs(A), abs(B)).bit_length()
    return {'multiplier': mult, 'a': a, 'b': b, 'm': m, 'n': n, 'full_primitive_height_bits': height, 'exact_valuation': V, 'gain_lower_bits': V - height, 'common_denominator_exponent': E}
