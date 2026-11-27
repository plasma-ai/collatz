"""Exact modular arithmetic and finite rational-approximation constructions."""

from fractions import Fraction
from math import comb, factorial, lcm

from gmpy2 import mpq


def valuation(value):
    if value == 0:
        raise ValueError('valuation requires a nonzero integer')
    value = abs(int(value))
    return (value & -value).bit_length() - 1


def limit_mod(precision):
    modulus = 1 << precision
    value = 1
    for h in range(precision - 2):
        value = (value + (value * value << (h + 2))) % modulus
    return value


def eta_mod(limit, precision):
    value = 0
    for bits in range(1, precision + 1):
        modulus = 1 << (bits + 2)
        if (pow(3, value + 3, modulus) * limit + 1) % modulus:
            value += 1 << (bits - 1)
        if (pow(3, value + 3, modulus) * limit + 1) % modulus:
            raise ValueError('root lift failed')
    return value


def exact_cofactor(h, unit, precision):
    return (pow(9, (1 << h) * unit, 1 << (precision + h + 3)) - 1) >> (h + 3)


def reconstruct(value, bits):
    previous, remainder = 1 << bits, value % (1 << bits)
    previous_den, denominator = 0, 1
    bound = 1 << (bits // 2)
    while remainder >= bound:
        quotient = previous // remainder
        previous, remainder = remainder, previous - quotient * remainder
        previous_den, denominator = denominator, previous_den - quotient * denominator
    return remainder, denominator


def log_pade(order):
    q = [
        sum(comb(order, k) ** 2 * comb(k, j) for k in range(j, order + 1))
        for j in range(order + 1)
    ]
    p = [Fraction(0)] + [
        sum(Fraction(q[k] * (-1) ** (j - k + 1), j - k) for k in range(j))
        for j in range(1, order + 1)
    ]
    denominator = lcm(*range(1, order + 1))
    return q, p, denominator


def nested_coefficients(symmetric, degree=50):
    base = [
        Fraction(1, 2 * j + 1) if symmetric else Fraction((-1) ** j, j + 1)
        for j in range(degree + 2)
    ]
    reciprocal = [Fraction(1)]
    for n in range(1, degree + 2):
        reciprocal.append(-sum(base[j] * reciprocal[n - j] for j in range(1, n + 1)))
    logarithm = [Fraction(0)]
    for n in range(1, degree + 2):
        logarithm.append(
            sum(j * base[j] * reciprocal[n - j] for j in range(1, n + 1)) / n
        )
    if symmetric:
        logarithm = [Fraction(0)] + [
            logarithm[n] - Fraction(1, 2 * n) for n in range(1, degree + 2)
        ]
        coefficients = [
            -sum(logarithm[j + 1] * reciprocal[n - j] for j in range(n + 1))
            for n in range(degree + 1)
        ]
    else:
        coefficients = [
            -2 * sum(logarithm[j + 1] * reciprocal[n - j] for j in range(n + 1))
            - (3 if n == 0 else 0)
            for n in range(degree + 1)
        ]
    return [mpq(x.numerator, x.denominator) for x in coefficients]


def diagonal_value(coefficients, order, argument):
    matrix = [
        [coefficients[k - j] for j in range(1, order + 1)] + [-coefficients[k]]
        for k in range(order + 1, 2 * order + 1)
    ]
    for column in range(order):
        pivot = next((row for row in range(column, order) if matrix[row][column]), None)
        if pivot is None:
            raise ValueError('singular Pade system')
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        scale = matrix[column][column]
        matrix[column] = [x / scale for x in matrix[column]]
        for row in range(order):
            if row != column and matrix[row][column]:
                scale = matrix[row][column]
                matrix[row] = [
                    x - scale * y for x, y in zip(matrix[row], matrix[column])
                ]
    q = [mpq(1)] + [matrix[j][-1] for j in range(order)]
    p = [
        sum(q[j] * coefficients[k - j] for j in range(k + 1)) for k in range(order + 1)
    ]
    for k in range(order + 1, 2 * order + 1):
        if sum(q[j] * coefficients[k - j] for j in range(order + 1)):
            raise ValueError('Pade cancellation failed')
    return sum(x * argument**j for j, x in enumerate(p)) / sum(
        x * argument**j for j, x in enumerate(q)
    )


def delta_residue(x, precision):
    modulus = 1 << (precision + 2)
    target = (
        -3 * (x.numerator + x.denominator) * pow(x.denominator, -1, modulus) % modulus
    )
    if target % 8 != 1:
        raise ValueError('not in the even exponent branch')
    value = 0
    for bits in range(1, precision):
        modulus = 1 << (bits + 3)
        if pow(3, value, modulus) != target % modulus:
            value += 1 << bits
        if pow(3, value, modulus) != target % modulus:
            raise ValueError('delta lift failed')
    return value


def generic_initial_cofactor(limit, precision):
    modulus = 1 << (precision + 3)
    exponential = 1
    for n in range(1, precision + 4):
        fact = factorial(n)
        power = valuation(fact)
        if 3 * n - power >= precision + 3:
            continue
        exponential += (pow(8 * limit, n, 1 << (precision + 3 + power)) >> power) * pow(
            fact >> power, -1, modulus
        )
    return ((exponential - 1) % modulus) >> 3
