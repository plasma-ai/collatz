"""Exact finite checks of the full source-rank formula."""

from __future__ import annotations

from flint import fmpq, fmpq_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def ck(ok: bool, label: str) -> None:
    """Require an exact check even under optimized Python."""
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)


def depth(j: int) -> int:
    """Return the quadratic-depth schedule."""
    return j * j + 2


def source(j: int) -> fmpq:
    """Return the exact three-step source."""
    q = fmpq(3, 2)
    return (
        2**j
        + 2 ** (j - 1) * q ** depth(j)
        + 2 ** (j - 2) * q ** (depth(j) + depth(j - 1))
    )


def v2(value: int) -> int:
    """Return the finite order of a nonzero integer."""
    value = abs(value)
    if value == 0:
        raise ValueError('zero has no finite valuation')
    return (value & -value).bit_length() - 1


def main() -> int:
    """Check the stated finite range and the pd comparison identities."""
    evidence_parser(__doc__, quick=False).parse_args()
    for c in (3, 5):
        for n in (1, 3, 4, 6, 9, 12):
            matrix = fmpq_mat(
                [[source(c + i + 3 * j) for j in range(n)] for i in range(n)]
            )
            determinant = matrix.det()
            ck(determinant != 0, 'source determinant is nonzero')
            expected = (
                n * (c - 2)
                + 2 * n * (n - 1)
                - sum(2 * (c + 4 * i) ** 2 - 2 * (c + 4 * i) + 5 for i in range(n))
            )
            actual = v2(int(determinant.numerator)) - v2(int(determinant.denominator))
            ck(actual == expected, 'exact determinant valuation formula')
    clock = 0
    for j in range(30):
        d, next_d = depth(j), depth(j + 1)
        score = 3 * d - 2 * clock
        next_score = 3 * next_d - 2 * (clock + d + 1)
        ck(next_score - score == -2 * j * j + 6 * j - 3, 'anchor score increment')
        if j >= 3:
            ck(next_score < score, 'eventual strict decrease of anchor scores')
        for r in range(d):
            ck(
                (score - 5 * r >= next_score) == (5 * (d - r) >= 3 * next_d - 2),
                'interior comparison retains every possible pd time',
            )
        ck(-2 * (clock + d) < next_score, 'even time is not pd')
        clock += d + 1
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
