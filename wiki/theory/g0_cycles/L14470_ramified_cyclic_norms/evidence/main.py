"""Check the four cyclic norm gcds of L14470 with integer arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L14470_ramified_cyclic_norms/evidence/main.py

Both modes check the same four examples in a few seconds. The valuation
bound for arbitrary words is proved separately.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser

# Length, sum, p, s, a, floor of minimum, cyclic gcd and word.
ROWS = (
    (48, 81, 7, 2, 2, 3, 49, '222122122122122212212212212212221221221221221212'),
    (49, 83, 5, 2, 2, 3, 25, '1221221222122122122122122212212212212221221221222'),
    (51, 84, 13, 1, 2, 3, 169, '121221221221221221212222211212212212122122122122122'),
    (
        74,
        118,
        5,
        2,
        3,
        27,
        125,
        '22121221212212122121221212212122121221212112121221212211122121221212212222',
    ),
)


def valuation(x: int, p: int) -> int:
    """Count factors of p in a nonzero integer."""
    if not x:
        raise ValueError('zero has no finite valuation')
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def odd_norm(word: str) -> int:
    """Take the odd part of the absolute norm after X = 2Y."""
    n = len(word) + 1
    constant = 3 << (word.count('2') - 1)
    # Multiplication by the scaled P in the basis 1, Y, ..., Y^(n-1).
    column = [0] * n
    shift = 0
    for i, letter in enumerate(word):
        column[n - 2 - i] = 1 << shift
        shift += letter == '2'
    matrix = []
    for _ in range(n):
        matrix.append(column)
        column = [constant * column[-1], *column[:-1]]

    # Fraction-free elimination on the transpose. Only the absolute value matters.
    previous = 1
    for i in range(n - 1):
        pos = next(j for j in range(i, n) if matrix[j][i])
        matrix[i], matrix[pos] = matrix[pos], matrix[i]
        pivot = matrix[i]
        for row in matrix[i + 1 :]:
            factor = row[i]
            for j in range(i + 1, n):
                row[j], rem = divmod(pivot[i] * row[j] - factor * pivot[j], previous)
                if rem:
                    raise ArithmeticError('inexact elimination')
        previous = pivot[i]
    det = abs(matrix[-1][-1])
    return det >> valuation(det, 2)


def main() -> int:
    """Check every phase numerator and enough norms to pin the gcd."""
    evidence_parser('Check four examples of ramification.').parse_args()
    checker = Checker()
    for k, e, p, s, a, minimum, expected, word in ROWS:
        rotations = [word[j:] + word[:j] for j in range(k)]
        valid = set(word) == {'1', '2'} and len(word) == k and sum(map(int, word)) == e
        checker.check(f'primitive word at {k}', valid and len(set(rotations)) == k)
        d = (1 << e) - 3**k
        values = []
        for rotation in rotations:
            x = total = 0
            for letter in rotation:
                x = 3 * x + (1 << total)
                total += int(letter)
            values.append(x)
        checker.check(f'minimum at {k}', d > expected and min(values) // d == minimum)
        checker.check(f'common gcd at {k}', {gcd(d, x) for x in values} == {p})
        checker.check(
            f'valuations at {k}', (valuation(d, p), valuation(k + 1, p)) == (a, s)
        )
        checker.check(f'lower bound at {k}', p ** min(a, 1 + s) == expected)
        upper = 0
        for rotation in rotations[:5]:
            upper = gcd(upper, odd_norm(rotation))
            if upper == expected:
                break
        checker.check(f'upper bound at {k}', upper == expected, f'got {upper}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
