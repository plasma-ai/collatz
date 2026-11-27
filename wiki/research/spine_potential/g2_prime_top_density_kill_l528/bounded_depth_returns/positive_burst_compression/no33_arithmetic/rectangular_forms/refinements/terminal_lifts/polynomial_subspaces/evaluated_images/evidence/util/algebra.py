"""Exact native binary windows and fraction-free polynomial cofactors."""

from __future__ import annotations

import math

import flint


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def word(name, length):
    if name == 'tm':
        return [j.bit_count() % 2 for j in range(length)]
    if name == 'p10':
        pattern = [1, 0, 1, 0, 0, 1, 0, 1, 0, 1]
        return [pattern[j % 10] for j in range(length)]
    raise ValueError(name)


def setup(name, n, anchor=None):
    m = 18 * n if anchor is None else anchor
    bits = word(name, m + 2 * n + 2)
    prefix = [0]
    for bit in bits:
        prefix.append(prefix[-1] + bit)

    def exponent(h):
        return h * (h - 1) // 2 + prefix[m + h] - prefix[m]

    c = n // 2 + 1
    c += int((bits[m - c], bits[m + 1 - c]) == (1, 0))
    return m, bits, exponent, c


def cramer(rows, columns, exponent):
    y = flint.fmpz_poly([0, 1])
    size = len(rows)
    matrix = [[y ** exponent(i - k) for k in columns] for i in rows]
    previous = flint.fmpz_poly(1)
    for k in range(size):
        pivot = matrix[k][k]
        require(pivot != 0, 'nonzero fraction-free pivot')
        for i in range(size):
            if i == k:
                continue
            entry = matrix[i][k]
            for j in range(size + 1):
                if j != k:
                    numerator = pivot * matrix[i][j] - entry * matrix[k][j]
                    quotient, remainder = divmod(numerator, previous)
                    require(remainder == 0, 'exact fraction-free division')
                    matrix[i][j] = quotient
            matrix[i][k] = flint.fmpz_poly(0)
        previous = pivot
    denominator = matrix[0][0]
    require(all(matrix[k][k] == denominator for k in range(size)), 'cofactor diagonal')
    vector = [matrix[i][size] for i in range(size)] + [-denominator]
    for i in rows:
        require(
            sum(
                (y ** exponent(i - k) * v for k, v in zip(columns, vector)),
                flint.fmpz_poly(),
            )
            == 0,
            'original cofactor row',
        )
    return vector


def val(polynomial):
    return next((i for i, x in enumerate(polynomial) if x), None)


def log2int(value):
    """Descriptive decimal only: no obligation is decided by this value."""
    require(value > 0, 'positive logarithm argument')
    shift = max(0, value.bit_length() - 53)
    return math.log2(value >> shift) + shift


def vp(value, prime):
    require(value != 0, 'finite valuation')
    value = abs(value)
    order = 0
    while value % prime == 0:
        value //= prime
        order += 1
    return order
