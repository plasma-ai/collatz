"""Exact ternary polynomial arithmetic and small-prime linear algebra.

The fixed trace-word checker uses no search. NumPy stores only residues
modulo 3 or 5 during elimination; every intermediate product is below 25.
"""

from __future__ import annotations

import numpy as np

Poly = list[int]


def trim(poly: Poly) -> Poly:
    """Remove trailing zero coefficients in place."""
    while len(poly) > 1 and not poly[-1]:
        poly.pop()
    return poly


def remainder(left: Poly, right: Poly) -> Poly:
    """Divide in F_3[z], returning only the remainder."""
    result = trim(left[:])
    inverse = pow(right[-1], -1, 3)
    while len(result) >= len(right) and any(result):
        scale = result[-1] * inverse % 3
        shift = len(result) - len(right)
        for index, value in enumerate(right):
            result[index + shift] = (result[index + shift] - scale * value) % 3
        trim(result)
    return result


def gcd(left: Poly, right: Poly) -> Poly:
    """Return the monic gcd over F_3."""
    left, right = trim(left[:]), trim(right[:])
    while any(right):
        left, right = right, remainder(left, right)
    return [(value * pow(left[-1], -1, 3)) % 3 for value in left]


def multiply(left: Poly, right: Poly, modulus: Poly) -> Poly:
    """Multiply two residues in the specified quotient of F_3[z]."""
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] = (result[i + j] + x * y) % 3
    return remainder(trim(result), modulus)


def power(base: Poly, exponent: int, modulus: Poly) -> Poly:
    """Exponentiate by squaring in the specified quotient."""
    result = [1]
    while exponent:
        if exponent & 1:
            result = multiply(result, base, modulus)
        base = multiply(base, base, modulus)
        exponent >>= 1
    return result


def prime_divisors(value: int) -> list[int]:
    """Return all distinct prime divisors by exact trial division."""
    result, prime = [], 2
    while prime * prime <= value:
        if value % prime == 0:
            result.append(prime)
            while value % prime == 0:
                value //= prime
        prime += 1
    if value > 1:
        result.append(value)
    return result


def difference(left: Poly, right: Poly) -> Poly:
    """Subtract polynomials over F_3."""
    result = [0] * max(len(left), len(right))
    for index in range(len(result)):
        result[index] = (
            (left[index] if index < len(left) else 0)
            - (right[index] if index < len(right) else 0)
        ) % 3
    return trim(result)


def is_primitive(modulus: Poly) -> bool:
    """Check irreducibility by Frobenius, then the full order of z."""
    degree = len(modulus) - 1
    z = [0, 1]
    if power(z, 3**degree, modulus) != z:
        return False
    for prime in prime_divisors(degree):
        test = difference(power(z, 3 ** (degree // prime), modulus), z)
        if gcd(test, modulus) != [1]:
            return False
    order = 3**degree - 1
    return all(
        power(z, order // prime, modulus) != [1] for prime in prime_divisors(order)
    )


def trace(value: Poly, modulus: Poly) -> int:
    """Compute the field trace and verify that it lies in F_3."""
    degree = len(modulus) - 1
    result = [0] * degree
    for _ in range(degree):
        for index, coefficient in enumerate(value):
            result[index] = (result[index] + coefficient) % 3
        value = power(value, 3, modulus)
    if any(result[1:]):
        raise ValueError('trace did not lie in the base field')
    return result[0]


def trace_word(modulus: Poly, count: int) -> tuple[list[int], list[int]]:
    """Generate normalized trace squares and their unique binary ratios."""
    degree = len(modulus) - 1
    traces = [trace(power([0, 1], j, modulus), modulus) for j in range(degree)]
    for start in range(count - degree):
        traces.append(-sum(modulus[j] * traces[start + j] for j in range(degree)) % 3)
    signs = [(1 + value * value) % 3 for value in traces]
    inverse = pow(signs[0], -1, 3)
    signs = [value * inverse % 3 for value in signs]
    bits = [int(signs[j + 1] != signs[j]) for j in range(count - 1)]
    return signs, bits


def recurrence(sequence: list[int], prime: int = 3) -> Poly:
    """Compute a finite linear recurrence by Berlekamp--Massey."""
    current, previous, length, shift, last = [1], [1], 0, 1, 1
    for index, value in enumerate(sequence):
        delta = (
            value + sum(current[j] * sequence[index - j] for j in range(1, length + 1))
        ) % prime
        if not delta:
            shift += 1
            continue
        old = current[:]
        scale = delta * pow(last, -1, prime) % prime
        current += [0] * max(0, len(previous) + shift - len(current))
        for j, coefficient in enumerate(previous):
            current[j + shift] = (current[j + shift] - scale * coefficient) % prime
        if 2 * length <= index:
            length, previous, last, shift = index + 1 - length, old, delta, 1
        else:
            shift += 1
    return current[: length + 1]


def rank(matrix: list[list[int]], prime: int) -> int:
    """Compute exact rank by bounded-residue Gaussian elimination."""
    array = np.array(matrix, dtype=np.int64) % prime
    level = 0
    for column in range(array.shape[1]):
        candidates = np.flatnonzero(array[level:, column])
        if not len(candidates):
            continue
        pivot = level + int(candidates[0])
        array[[level, pivot]] = array[[pivot, level]]
        array[level] = array[level] * pow(int(array[level, column]), -1, prime) % prime
        array[level + 1 :] = (
            array[level + 1 :] - array[level + 1 :, column, None] * array[level]
        ) % prime
        level += 1
        if level == array.shape[0]:
            break
    return level


def solve(matrix: list[list[int]], rhs: list[int], prime: int) -> list[int]:
    """Solve a square system, rejecting every singular pivot."""
    count = len(rhs)
    array = (
        np.array(
            [[*row, value] for row, value in zip(matrix, rhs, strict=True)],
            dtype=np.int64,
        )
        % prime
    )
    for column in range(count):
        candidates = np.flatnonzero(array[column:, column])
        if not len(candidates):
            raise ValueError(f'singular square system at column {column}')
        pivot = column + int(candidates[0])
        array[[column, pivot]] = array[[pivot, column]]
        array[column] = (
            array[column] * pow(int(array[column, column]), -1, prime) % prime
        )
        for row in range(count):
            if row != column and array[row, column]:
                array[row] = (array[row] - array[row, column] * array[column]) % prime
    return [int(value) for value in array[:, -1]]


def evaluate(poly: Poly, point: Poly, modulus: Poly) -> Poly:
    """Evaluate an F_3 polynomial at a field element by Horner's rule."""
    result = [0]
    for coefficient in reversed(poly):
        result = multiply(result, point, modulus)
        result[0] = (result[0] + coefficient) % 3
        trim(result)
    return result
