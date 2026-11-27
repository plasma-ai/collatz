"""Check singleton-phase product identities using exact rational arithmetic.

Four examples; all nonempty words of lengths 1..8; three periodic tests;
equal-factor formulas at scales 1/2,1,2. Standard library plus Checker.
Runtime: a few seconds. These are finite checks, not the universal proof.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
from math import prod

from tools import Checker, evidence_parser

Vector = tuple[Q, ...]
Matrix = tuple[Vector, ...]
Word = tuple[int, ...]


def mul(a: Matrix, b: Matrix) -> Matrix:
    """Multiply rational matrices."""
    return tuple(
        tuple(
            sum(x * y for x, y in zip(row, col, strict=True))
            for col in zip(*b, strict=True)
        )
        for row in a
    )


def pair(u: Vector, v: Vector, p: Vector, q: Vector) -> tuple[Matrix, ...]:
    """Build the two singleton-phase digit matrices."""
    return tuple(
        ((Q(0), *row), (col[0], Q(0), Q(0)), (col[1], Q(0), Q(0)))
        for col, row in ((u, p), (v, q))
    )


def matrix(word: Word, matrices: tuple[Matrix, ...]) -> Matrix:
    """Read digits by multiplying on the left."""
    value = ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)))
    for bit in word:
        value = mul(matrices[bit], value)
    return value


def factors(u: Vector, v: Vector, p: Vector, q: Vector) -> Matrix:
    """Compute all four positive two-step factors."""
    return tuple(
        tuple(sum(x * y for x, y in zip(row, col, strict=True)) for row in (p, q))
        for col in (u, v)
    )


def cyclic_products(word: Word, d: Matrix) -> tuple[Q, tuple[Q, Q]]:
    """Return the full and alternating cyclic pair products."""
    edges = [d[word[i - 1]][word[i]] for i in range(len(word))]
    return prod(edges), (prod(edges[::2]), prod(edges[1::2]))


def main() -> int:
    """Verify the finite product and spectral-factor obligations."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    examples = (
        ((Q(2), Q(3)), (Q(5), Q(7)), (Q(1), Q(0)), (Q(0), Q(1))),
        ((Q(1), Q(2)), (Q(2), Q(1)), (Q(1, 3), Q(1, 3)), (Q(1, 3), Q(1, 3))),
        ((Q(1), Q(1)), (Q(1), Q(1)), (Q(1), Q(0)), (Q(0), Q(1))),
        ((Q(1), Q(2)), (Q(3), Q(5)), (Q(2), Q(4)), (Q(1), Q(2))),
    )
    words = 0
    for family, data in enumerate(examples):
        matrices, d = pair(*data), factors(*data)
        for length in range(1, 9):
            for word in product((0, 1), repeat=length):
                m = matrix(word, matrices)
                full, alternating = cyclic_products(word, d)
                if length % 2:
                    squared = mul(m, m)
                    check.check(
                        f'odd squared eigenvalues {family} {word}',
                        squared[0][0] == full and squared[1][1] + squared[2][2] == full,
                    )
                else:
                    check.check(
                        f'even two eigenvalues {family} {word}',
                        sorted((m[0][0], m[1][1] + m[2][2])) == sorted(alternating),
                    )
                words += 1
    check.check('all example words covered', words == 2040)
    a, b, c, d = Q(2), Q(3), Q(5), Q(7)
    table = ((a, b), (c, d))
    check.check('001 squared radius', cyclic_products((0, 0, 1), table)[0] == a * b * c)
    check.check('011 squared radius', cyclic_products((0, 1, 1), table)[0] == d * b * c)
    table = ((a, b), (c, a))
    check.check(
        '00011 squared radius',
        cyclic_products((0, 0, 0, 1, 1), table)[0] == a**3 * b * c,
    )
    check.check(
        '01001 squared radius',
        cyclic_products((0, 1, 0, 0, 1), table)[0] == a * (b * c) ** 2,
    )
    check.check(
        '000111 phase radii',
        sorted(cyclic_products((0, 0, 0, 1, 1, 1), table)[1])
        == sorted((a**2 * b, a**2 * c)),
    )
    check.check(
        '010101 phase radii',
        sorted(cyclic_products((0, 1, 0, 1, 0, 1), table)[1]) == sorted((b**3, c**3)),
    )
    for scale in (Q(1, 2), Q(1), Q(2)):
        value = scale**2
        u, v = (Q(1), Q(2)), (Q(2), Q(1))
        p = q = (value / 3, value / 3)
        matrices = pair(u, v, p, q)
        for length in range(1, 9):
            for word in product((0, 1), repeat=length):
                m = matrix(word, matrices)
                first, last = word[0], word[-1]
                col, row = (u, v)[last], (p, q)[first]
                k = length // 2
                if length % 2:
                    expected = (
                        (Q(0), value**k * row[0], value**k * row[1]),
                        (value**k * col[0], Q(0), Q(0)),
                        (value**k * col[1], Q(0), Q(0)),
                    )
                else:
                    expected = (
                        (value**k, Q(0), Q(0)),
                        (
                            Q(0),
                            value ** (k - 1) * col[0] * row[0],
                            value ** (k - 1) * col[0] * row[1],
                        ),
                        (
                            Q(0),
                            value ** (k - 1) * col[1] * row[0],
                            value ** (k - 1) * col[1] * row[1],
                        ),
                    )
                check.check(f'equal-factor formula {scale} {word}', m == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
