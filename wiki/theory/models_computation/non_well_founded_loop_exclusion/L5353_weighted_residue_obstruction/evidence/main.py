"""Recompute the finite weighted-residue carry ranks exactly.

Run from the repository root with uv run --no-sync python. NumPy int64
arithmetic is exact here: modular factors are below 1009 and row-operation
intermediates have absolute value below 1009 squared. Runtime is under
two seconds. The written proof supplies the real-rank and boundary bridge.
"""

from __future__ import annotations

from math import isqrt

import numpy as np
from numpy.typing import NDArray

from tools import Checker, evidence_parser

MODULI = (1, 2, 3, 4, 6, 9, 12, 18, 27, 36, 54, 81, 108, 162)
PRIME = 1009
DIGITS = ((2, 0), (2, 1), (3, 0), (3, 1), (3, 2))
# Indices 0,1,2,3,4 denote f,t,0,1,2; read each word left to right.
CARRIES = (
    ((0, 2), (2, 0)),
    ((0, 3), (2, 1)),
    ((0, 4), (3, 0)),
    ((1, 2), (3, 1)),
    ((1, 3), (4, 0)),
    ((1, 4), (4, 1)),
)
IntMatrix = NDArray[np.int64]


def rank_mod_prime(source: IntMatrix) -> int:
    """Compute rank by exact elimination in the explicitly checked field."""
    matrix = source.copy() % PRIME
    rank = 0
    for column in range(matrix.shape[1]):
        choices = np.flatnonzero(matrix[rank:, column])
        if not len(choices):
            continue
        pivot = rank + int(choices[0])
        matrix[[rank, pivot]] = matrix[[pivot, rank]]
        inverse = pow(int(matrix[rank, column]), -1, PRIME)
        matrix[rank] = matrix[rank] * inverse % PRIME
        active = np.flatnonzero(matrix[rank + 1 :, column]) + rank + 1
        matrix[active] = (
            matrix[active] - matrix[active, column, None] * matrix[rank]
        ) % PRIME
        rank += 1
    return rank


def carry_matrix(modulus: int) -> IntMatrix:
    """Generate one log-weight equation per literal carry and start state."""
    rows: list[list[int]] = []
    for left, right in CARRIES:
        for start in range(modulus):
            row = [0] * (5 * modulus)
            endpoints: list[int] = []
            for word, sign in ((left, 1), (right, -1)):
                state = start
                for symbol in word:
                    row[symbol * modulus + state] += sign
                    base, digit = DIGITS[symbol]
                    state = (base * state + digit) % modulus
                endpoints.append(state)
            if endpoints[0] != endpoints[1]:
                raise ValueError('A proposed carry changes the residue endpoint')
            rows.append(row)
    return np.array(rows, dtype=np.int64)


def potential_matrix(modulus: int) -> IntMatrix:
    """Map the two base constants and m potential values to log weights."""
    basis = np.zeros((5 * modulus, modulus + 2), dtype=np.int64)
    for symbol, (base, digit) in enumerate(DIGITS):
        for start in range(modulus):
            row = symbol * modulus + start
            basis[row, base - 2] = 1
            basis[row, 2 + (base * start + digit) % modulus] += 1
            basis[row, 2 + start] -= 1
    return basis


def main() -> int:
    """Check exactly the finite scope stated by L5353."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    if not checker.check(
        '1009 is prime', all(PRIME % d for d in range(2, isqrt(PRIME) + 1))
    ):
        return checker.finish()
    for data, expected in (
        ([[0, 0, 0], [0, 0, 0]], 0),
        ([[1, 2, 3], [2, 4, 6]], 1),
        ([[1, 0], [0, 1], [1, 1]], 2),
        ([[1, 2, 3], [0, 1, 4], [0, 0, 1]], 3),
    ):
        checker.check(
            'rank routine on a known matrix',
            rank_mod_prime(np.array(data, dtype=np.int64)) == expected,
        )
    for modulus in MODULI:
        matrix = carry_matrix(modulus)
        basis = potential_matrix(modulus)
        checker.check(
            f'm={modulus}: carry matrix dimensions',
            matrix.shape == (6 * modulus, 5 * modulus),
        )
        checker.check(
            f'm={modulus}: potential columns satisfy every carry',
            bool(np.all(matrix @ basis == 0)),
        )
        checker.check(
            f'm={modulus}: potential rank is m+1',
            rank_mod_prime(basis) == modulus + 1,
        )
        checker.check(
            f'm={modulus}: carry rank is 4m-1',
            rank_mod_prime(matrix) == 4 * modulus - 1,
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
