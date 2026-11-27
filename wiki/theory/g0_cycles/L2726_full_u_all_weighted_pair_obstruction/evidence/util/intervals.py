"""Exact logarithm intervals and prime-power discrete logarithms.

Rational atanh remainder and unique digit lifts, with optimization-safe checks.
The implementation follows the derivation in the owning proof.
"""
from fractions import Fraction
from tools import Checker

CHECKER = Checker(quiet=True)
PREC = 10**100
TERMS = 128


def require(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise ValueError(message)


def atanh_log(u, v):
    """Integer enclosure, in units 1/PREC, of 2*atanh(u/v), 0<=u/v<=1/3."""
    require(0 <= 3 * u <= v, 'atanh domain')
    require(3 ** (2 * TERMS + 1) > 3 * PREC, 'atanh tail below 1/PREC')
    up, vp = u, v
    s = 0
    for j in range(TERMS):
        s += (2 * PREC * up) // ((2 * j + 1) * vp)
        up *= u * u
        vp *= v * v
    return s, s + TERMS + 1


LN2 = atanh_log(1, 3)


def ln(n):
    require(n > 0, 'positive logarithm input')
    k = n.bit_length() - 1
    lo, hi = atanh_log(n - 2**k, n + 2**k)
    return lo + k * LN2[0], hi + k * LN2[1]


def log2(n):
    lo, hi = ln(n)
    return Fraction(lo, LN2[1]), Fraction(hi, LN2[0])


def dlog_two_three_power(r, exponent):
    modulus, order = 3, 2
    result = 0 if r % 3 == 1 else 1
    for _ in range(1, exponent):
        modulus *= 3
        solutions = [
            result + j * order
            for j in range(3)
            if pow(2, result + j * order, modulus) == r % modulus
        ]
        require(len(solutions) == 1, 'unique base-2 lifting digit')
        result = solutions[0]
        order *= 3
    require(pow(2, result, modulus) == r % modulus, 'base-2 modular identity')
    return result


def dlog_three_two_power(r, exponent):
    sign = 1 if r % 8 in (1, 3) else -1
    target = sign * r
    modulus, order = 8, 2
    result = 0 if target % 8 == 1 else 1
    for _ in range(3, exponent):
        modulus *= 2
        solutions = [
            result + j * order
            for j in range(2)
            if pow(3, result + j * order, modulus) == target % modulus
        ]
        require(len(solutions) == 1, 'unique base-3 lifting digit')
        result = solutions[0]
        order *= 2
    require(pow(3, result, modulus) == target % modulus, 'base-3 modular identity')
    return sign, result
