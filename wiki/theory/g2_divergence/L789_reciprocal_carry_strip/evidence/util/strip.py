"""Finite-cell reciprocal strips; no modulus or period in the constructor."""

from __future__ import annotations

from collections import deque
from math import factorial


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def integer_bits(value: int, length: int) -> list[int]:
    """The low bits of a signed integer, including the sign extension."""
    return [(value >> n) & 1 for n in range(length)]


def bits_value(bits: list[int]) -> int:
    return sum(bit << n for n, bit in enumerate(bits))


def third_cell(bit: int, carry: int) -> tuple[int, int]:
    require(bit in (0, 1) and carry in (0, 1, 2), 'invalid division cell input')
    out = (bit - carry) % 2
    next_carry = (3 * out + carry - bit) // 2
    require(next_carry in (0, 1, 2), 'division carry left its alphabet')
    return out, next_carry


def add_cell(left: int, right: int, carry: int) -> tuple[int, int]:
    require(all(x in (0, 1) for x in (left, right, carry)), 'invalid adder input')
    total = left + right + carry
    return total % 2, total // 2


def reciprocal_strip(a: int, k: int, input_bits: list[int]) -> list[int]:
    """Digits of U/(3^k-2^a), using only the prescribed finite cells.

    Geometry consists of a binary delay cells and k ternary carry cells.
    The implementation never forms 3^k-2^a, an order, or a modular inverse.
    A deque represents the a one-step delay wires without an absolute clock.
    """
    require(a >= 1 and k >= 0, 'a must be positive and k nonnegative')
    delay = deque([0] * a)
    thirds = [0] * k
    add_carry = 0
    output = []
    for bit in input_bits:
        value, add_carry = add_cell(bit, delay.popleft(), add_carry)
        for j in range(k):
            value, thirds[j] = third_cell(value, thirds[j])
        output.append(value)
        delay.append(value)
    return output


def add_streams(left: list[int], right: list[int]) -> tuple[list[int], list[int]]:
    """Return output bits and the incoming carry at each column."""
    require(len(left) == len(right), 'unequal stream lengths')
    out, incoming = [], []
    carry = 0
    for s, d in zip(left, right):
        incoming.append(carry)
        value, carry = add_cell(s, d, carry)
        out.append(value)
    return out, incoming


def correction_bits(
    source_cell: tuple[int, int],
    target_cell: tuple[int, int],
    signed_input: int,
    length: int,
) -> list[int]:
    """Feed a specified signed integer through the two exponent strips.

    The caller supplies -sigma*eta (or -h*eta); the constructor needs no
    conductor or source/target anchor. Only the constant +/-1 inputs are
    used for the first-pair test.
    """
    a1, k1 = target_cell
    a0, k0 = source_cell
    first = reciprocal_strip(a1, k1, integer_bits(signed_input, length))
    return reciprocal_strip(a0, k0, first)


def rational_digits(base: int, denominator: int, length: int) -> list[int]:
    """Independent remainder control: digits of -base/denominator."""
    require(denominator > 0 and denominator % 2 == 1, 'nonpositive/even denominator')
    digits = []
    for _ in range(length):
        bit = base % 2
        digits.append(bit)
        base = (base + denominator * bit) // 2
    return digits


def toeplitz(segment: list[int]) -> list[list[int]]:
    require(len(segment) % 2 == 1 and bool(segment), 'invalid Toeplitz segment')
    m = len(segment) // 2
    return [[segment[m + j - i] for j in range(m + 1)] for i in range(m + 1)]


def division_free_det(matrix: list[list[int]], modulus: int) -> int:
    """Signed subset recurrence for the permutation polynomial, mod modulus."""
    size = len(matrix)
    require(modulus > 1 and all(len(row) == size for row in matrix), 'bad matrix/ring')
    values = [0] * (1 << size)
    values[0] = 1
    for mask in range(1 << size):
        row = mask.bit_count()
        if row == size:
            continue
        for column in range(size):
            if mask & (1 << column):
                continue
            inversions = (mask >> (column + 1)).bit_count()
            sign = -1 if inversions % 2 else 1
            new_mask = mask | (1 << column)
            values[new_mask] = (
                values[new_mask] + sign * values[mask] * matrix[row][column]
            ) % modulus
    return values[-1]


def precision(height: int, q: int) -> int:
    require(height >= 0 and q >= 1, 'invalid height or output precision')
    return max(q, factorial(height + 1).bit_length() + 1)


def valuation_symbol(value: int, q: int) -> tuple[int, int, bool]:
    valuation = q if value == 0 else min(q, (abs(value) & -abs(value)).bit_length() - 1)
    return value % (1 << q), valuation, value == 0


def wall_symbol(segment: list[int], height: int, q: int) -> tuple[int, int, bool]:
    """Recover A_q exactly for a binary Toeplitz matrix in a fixed height band."""
    require(
        len(segment) <= 2 * height + 1 and all(x in (0, 1) for x in segment),
        'segment outside the bounded-height binary domain',
    )
    p = precision(height, q)
    modulus = 1 << p
    residue = division_free_det(toeplitz(segment), modulus)
    signed = residue if residue < modulus // 2 else residue - modulus
    return valuation_symbol(signed, q)
