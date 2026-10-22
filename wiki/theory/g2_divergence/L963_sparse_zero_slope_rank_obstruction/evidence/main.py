"""Exact controls for the sparse zero-slope obstruction.

Run from the repository root with uv run --no-sync python <this path>.
Check powers of nine modulo 2^m for 3<=m<=12, prescribed one-runs
at memories one through three, all 32 length-five cyclic products of
one rational three-state example, and its actual positive carry segment.
Standard library and tools only. No solver, floating-point arithmetic or
files written. Full and quick modes coincide; expected runtime a few
seconds. These finite controls supplement the uniform analytic proof.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import permutations

from tools import Checker, evidence_parser

Weight = Q | None
Matrix = list[list[Weight]]


def v2(value: int) -> int:
    """Return the valuation of a nonzero integer."""
    if not value:
        raise ValueError('zero has no finite valuation')
    value = abs(value)
    return (value & -value).bit_length() - 1


def multiply(left: Matrix, right: Matrix) -> Matrix:
    """Multiply square max-plus matrices with explicit missing entries."""
    size = len(left)
    result = []
    for row in left:
        out = []
        for j in range(size):
            choices = [
                row[i] + right[i][j]
                for i in range(size)
                if row[i] is not None and right[i][j] is not None
            ]
            out.append(max(choices) if choices else None)
        result.append(out)
    return result


def cycle_mean(matrix: Matrix) -> Q:
    """Enumerate simple cycles; the test domain has three vertices."""
    means = []
    for length in range(1, len(matrix) + 1):
        for cycle in permutations(range(len(matrix)), length):
            edges = [matrix[cycle[i]][cycle[(i + 1) % length]] for i in range(length)]
            if all(weight is not None for weight in edges):
                means.append(sum(edges, Q(0)) / length)
    if not means:
        raise ValueError('no cycle')
    return max(means)


def bits(value: int, width: int | None = None) -> tuple[int, ...]:
    """Read a fixed block or a canonical positive word low bit first."""
    if width is None:
        if value < 1:
            raise ValueError('positive integer required')
        width = value.bit_length()
    return tuple((value >> i) & 1 for i in range(width))


ZERO = [[Q(1), Q(1), Q(1)], [None, Q(1), Q(1)], [None, None, Q(1)]]
ONE = [[Q(1), None, None], [Q(1), Q(1), None], [Q(1), Q(1), Q(4, 3)]]


def word_product(word: tuple[int, ...]) -> Matrix:
    """Use the declared prototype, whose matrices ignore the memory bit."""
    out = [[Q(0) if i == j else None for j in range(3)] for i in range(3)]
    for bit in word:
        out = multiply(out, ONE if bit else ZERO)
    return out


def rank(value: int) -> Q:
    """Use finite unit initial rows and zero terminal columns."""
    word = bits(value)
    row = [Q(1)] * 3
    for bit in word[1:]:
        matrix = ONE if bit else ZERO
        row = [
            max(row[i] + matrix[i][j] for i in range(3) if matrix[i][j] is not None)
            for j in range(3)
        ]
    return max(row)


def main() -> int:
    """Run the exact finite controls and return the actual check status."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    check.check(
        'valuation of successive squared powers of nine for exponents 0..8',
        all(v2(9 ** (1 << a) - 1) == a + 3 for a in range(9)),
    )
    groups = True
    powers = {}
    for m in range(3, 13):
        modulus = 1 << m
        orbit = {pow(9, a, modulus): a for a in range(1 << (m - 3))}
        groups &= len(orbit) == 1 << (m - 3)
        groups &= set(orbit) == set(range(1, modulus, 8))
        powers[m] = orbit
    check.check('complete power subgroups at all moduli 2^3 through 2^12', groups)
    prescribed = True
    for memory in (1, 2, 3):
        h = max(memory + 2, 3)
        m = h + memory + 3
        target = (1 << m) - (1 << h) + 1
        exponent = powers[m][target]
        prescribed &= exponent > 0
        prescribed &= bits(pow(9, exponent, 1 << m), m) == (
            (1,) + (0,) * (h - 1) + (1,) * (m - h)
        )
    check.check(
        'three prescribed long one-runs with sufficient memory reset', prescribed
    )
    check.check(
        'all 32 length-five prototype rates equal length plus one-third popcount',
        all(
            cycle_mean(word_product(bits(w, 5))) == 5 + Q(w.bit_count(), 3)
            for w in range(32)
        ),
    )
    check.check(
        'one-to-nine periodic rate equality fails exactly for the prototype',
        cycle_mean(word_product(bits(1, 5))) == Q(16, 3)
        and cycle_mean(word_product(bits(9, 5))) == Q(17, 3),
    )

    middle = (0,) * 8 + bits(1, 5) * 64 + (0,) * 4 + (1,) * 4
    word = bits(251, 8) + middle
    n = sum(bit << i for i, bit in enumerate(word))
    y = n
    guards = True
    for parity in (1, 1, 0):
        guards &= y > 1 and y % 2 == parity and y % 8 != 7
        y = (3 * y + 1) // 2 if parity else y // 2
    check.check(
        'literal positive 110 segment realizes a strict rational rank increase',
        guards
        and y == (9 * n + 5) // 8
        and n % 32 == y % 32 == 27
        and y.bit_length() == n.bit_length() + 1
        and rank(n) == Q(1106, 3)
        and rank(y) == Q(1171, 3),
    )
    damaged = [row[:] for row in ONE]
    damaged[2][2] = Q(1)
    out = [[Q(0) if i == j else None for j in range(3)] for i in range(3)]
    for bit in bits(9, 5):
        out = multiply(out, damaged if bit else ZERO)
    check.check(
        'removing the higher one slope removes the claimed rate gap',
        cycle_mean(out) == 5,
    )
    check.check('a wrong low residue is outside the power subgroup', 3 not in powers[8])
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
