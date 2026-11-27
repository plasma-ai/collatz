"""Exact inverse positivity on dyadic rationals and symbolic closure tests.

At each inverse step the power-of-two denominator decreases. Once it is an
integer, every legal native predecessor is a positive integer. A crossing below 1 must therefore occur within k inverse steps.
A return of 1 is only a lower bound, not necessarily an attained minimum.
"""

from fractions import Fraction as F
from functools import cache


@cache
def minimum(N, k):
    if k == 0:
        if not N >= 1:
            raise ArithmeticError('Certificate obligation failed: N >= 1')
        return (F(1), '')
    if N % 2 == 0:
        return minimum(N // 2, k - 1)
    here = F(N, 2**k)
    if here < 1:
        return (here, '')
    if N >= 2 * 3**k - 2**k:
        return (F(1), '')
    even, we = minimum(N, k - 1)
    best, word = (even, we + '0')
    numerator = N - 2 ** (k - 1)
    if numerator % 3 == 0:
        odd, wo = minimum(numerator // 3, k - 1)
        if odd < best:
            best, word = (odd, wo + '1')
    return (best, word)


def safe(x):
    return minimum(x.numerator, x.denominator.bit_length() - 1)[0] >= 1
