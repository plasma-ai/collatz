"""Exact finite-field stages and complete original-bank forms."""

from fractions import Fraction
from functools import lru_cache
from math import gcd

from tools import Checker

CHECKER = Checker(quiet=True)
MODULI = {2: 0b111, 4: 0b10011, 6: 0b1000011,
          8: 0b100011101, 10: 0b10000001001}


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ArithmeticError(message)


def multiply(x, y, modulus, degree):
    result = 0
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x >> degree:
            x ^= modulus
    return result


@lru_cache(maxsize=None)
def stage(k):
    degree = 2 * k
    modulus = MODULI[degree]
    length = 2**degree - 1
    powers, signs = [], []
    x = 1
    for _ in range(length):
        powers.append(x)
        y, trace = x, 0
        for _ in range(degree):
            trace ^= y
            y = multiply(y, y, modulus, degree)
        require(trace in (0, 1), 'field trace is binary')
        signs.append(1 - 2 * trace)
        x = multiply(x, 2, modulus, degree)
    require(x == 1 and set(powers) == set(range(1, length + 1)),
            'chosen field element has full multiplicative order')
    signs[length // 2] *= -1
    return tuple(signs)


def source(kmax):
    blocks = [(8, 3), (8, 3), (8, 2)]
    for k in range(1, kmax + 1):
        for sign in stage(k):
            gaps = (2, 3) if sign == 1 else (3, 2)
            blocks.extend((k + 8, gap) for gap in gaps)
    return blocks


def prefix(blocks, multiplier, offset):
    odd_count, clock, intercept = 0, 0, 0
    for depth, gap in blocks:
        local = offset * 2**depth * (multiplier + 4 * (2**gap - 1))
        intercept = multiplier**(depth + 1) * intercept + 2**clock * local
        odd_count += depth + 1
        clock += depth + gap + 2
    return odd_count, clock, intercept


def shortcut_prefix(blocks, multiplier, offset):
    """Independent step-by-step composition, rather than the block formula."""
    odd_count, clock, intercept = 0, 0, 0
    for depth, gap in blocks:
        for odd in [1] * depth + [0, 1] + [0] * gap:
            if odd:
                odd_count += 1
                intercept *= multiplier
            else:
                intercept += offset * 2**clock
            clock += 1
    return odd_count, clock, intercept


def valuation(value):
    value = Fraction(value)
    if not value:
        raise ValueError('valuation requires a nonzero input')
    numerator, denominator = abs(value.numerator), value.denominator
    return ((numerator & -numerator).bit_length()
            - (denominator & -denominator).bit_length())


def polyval(coefficients, value):
    result = Fraction(0)
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


def cross_polynomial(q0, r0, q1, r1):
    result = [0] * max(len(q0) + len(r1) - 1, len(q1) + len(r0) - 1)
    for i, x in enumerate(q0):
        for j, y in enumerate(r1):
            result[i + j] += x * y
    for i, x in enumerate(q1):
        for j, y in enumerate(r0):
            result[i + j] -= x * y
    return result


def original_form(q, r, k, multiplier=3, offset=1):
    n, depth = len(q) - 1, k + 8
    u, v = multiplier**(depth + 1), 2**(depth + 4)
    z = Fraction(v, u)
    w = 2 * z * z
    sigma = (2 * multiplier + 40) + (3 * multiplier + 52) * z
    xi = (4 - multiplier) * z - 16
    odd_count, clock, intercept = prefix(source(k - 1), multiplier, offset)
    qval, rval = polyval(q, w), polyval(r, w)
    clearing = 32 * u**(2 * n + 2)
    slope = clearing * multiplier**odd_count * qval * (1 - w)
    constant = clearing * intercept * qval * (1 - w)
    constant += offset * 2**clock * u**(2 * n + 2) * z * (
        sigma * qval + xi * (1 - w) * rval)
    require(slope.denominator == constant.denominator == 1,
            'full prefix and specialized denominator clear integrally')
    return int(slope), int(constant)


def primitive_pair(slope, constant):
    content = gcd(slope, constant)
    require(content > 0, 'specialized form is nonzero')
    return slope // content, constant // content, content
