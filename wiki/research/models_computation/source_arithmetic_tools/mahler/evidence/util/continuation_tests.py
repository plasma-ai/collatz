"""Exact boundary-data, truncation, transition and digit-benchmark controls."""

from __future__ import annotations

import math
from fractions import Fraction as F

import flint

from .checks import require
from .interval_banks import A, B, N
from .paired import fq, rational
from .quadratic import CS, Q, heads, thue


def determinant(rows: list[list[F]]) -> F:
    """Take an exact rational determinant."""
    return rational(flint.fmpq_mat([[fq(x) for x in row] for row in rows]).det())


def matrix(h: list[F], n: int, d: int, start: int) -> list[list[F]]:
    """Form the complete quadratic cancellation rows."""
    return [[Q ** (t * j) * h[start + t + j] for j in range(d + 1)] for t in range(n)]


def replay() -> dict[str, object]:
    """Check the specified boundary counterexample and finite price fixtures."""
    bits = thue(40)
    changed = bits.copy()
    changed[25] ^= 1
    h0, _ = heads(bits, 40)
    h1, _ = heads(changed, 40)
    require(
        matrix(h0, 4, 7, 9) == matrix(h1, 4, 7, 9), 'old cancellation rows unchanged'
    )
    new0, new1 = matrix(h0, 5, 9, 12), matrix(h1, 5, 9, 12)
    differences = [
        (t, j) for t in range(5) for j in range(10) if new0[t][j] != new1[t][j]
    ]
    require(differences == [(4, 9)], 'one actual boundary entry changes')
    columns = [0, 1, 2, 3, 9]
    squares = [[[row[j] for j in columns] for row in mat] for mat in (new0, new1)]
    values = [determinant(m) for m in squares]
    require(
        all(values) and values[0] != values[1], 'extended minor depends on new boundary'
    )
    for m in squares:
        center = determinant([row[1:4] for row in m[1:4]])
        northwest = determinant([row[:4] for row in m[:4]])
        southeast = determinant([row[1:] for row in m[1:]])
        northeast = determinant([row[1:] for row in m[:4]])
        southwest = determinant([row[:4] for row in m[1:]])
        require(
            determinant(m) * center == northwest * southeast - northeast * southwest,
            'complete condensation identity holds with its boundary',
        )
    truncations = []
    for cutoff in (12, 24, 48, 96):
        head = sum((F(2 ** A(k) * N(k), 5 * 3 ** B(k)) for k in range(cutoff)), F(0))
        pair = [F(27), 35 + CS * head]
        den = math.lcm(*(x.denominator for x in pair))
        a, b = [int(den * x) for x in pair]
        content = math.gcd(a, b)
        a, b = a // content, b // content
        require(
            a == 3 ** (B(cutoff - 1) + 10) and b % 3 and a > 0 and b > 0,
            'full primitive rational-head coefficients',
        )
        valuation = A(cutoff) + 11
        require(
            max(a, b) > 2**valuation, 'head height already exceeds its binary contact'
        )
        truncations.append(
            {'cutoff': cutoff, 'valuation': valuation, 'height': max(a, b).bit_length()}
        )
    transitions = 0
    for precision in range(1, 7):
        for width in range(1, 5):
            for rho in range(1 << precision):
                for block in range(1 << width):
                    old = [[1, rho], [0, 1 << precision]]
                    new = [
                        [old[0][j] + block * old[1][j] for j in (0, 1)],
                        [(1 << width) * old[1][j] for j in (0, 1)],
                    ]
                    require(
                        new
                        == [
                            [1, rho + (block << precision)],
                            [0, 1 << (precision + width)],
                        ],
                        'full binary image transition',
                    )
                    transitions += 1
    digit = []
    for exponent in (1, 2, 16, 128, 1000):
        value = 3**exponent
        powers = [1 << j for j in range(value.bit_length()) if value >> j & 1]
        require(
            sum(powers) == value and powers[0] == 1, 'complete binary unit expansion'
        )
        require(math.gcd(*powers, value) == 1, 'primitive binary benchmark tuple')
        digit.append({'exponent': exponent, 'terms': len(powers) + 1})
    return {
        'boundary_entries': differences,
        'truncations': truncations,
        'transitions': transitions,
        'digit_benchmark': digit,
    }
