"""Check rank-one geometric moments and the four finite strict-step patterns.

Exact rational matrices, three binary scales, both reset parities, all
words of lengths 0..8; four segment families with K=1..16. These are
finite scope checks of the identities, not independent proof review.
Expected runtime: a few seconds.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser

Matrix = tuple[tuple[Q, ...], ...]


def mul(a: Matrix, b: Matrix) -> Matrix:
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def scale(a: Matrix, value: Q) -> Matrix:
    return tuple(tuple(value * x for x in row) for row in a)


def shortcut(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def main() -> int:
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    reset: Matrix = tuple((Q(1), Q(0), Q(0)) for _ in range(3))
    other: Matrix = ((Q(1), Q(0), Q(0)), (Q(0), Q(1, 2), Q(1, 2)), (Q(0), Q(1, 2), Q(1, 2)))
    identity: Matrix = tuple(tuple(Q(i == j) for j in range(3)) for i in range(3))
    count = 0
    for lam in (Q(1, 2), Q(1), Q(2)):
        for reset_bit in (0, 1):
            pair = (scale(reset, lam), scale(other, lam))
            if reset_bit:
                pair = pair[::-1]
            f, t = pair
            a = b = c = reset
            checker.check(
                f'exact carries {lam} reset {reset_bit}',
                mul(a, f) == mul(f, a) and mul(b, f) == mul(t, a)
                and mul(c, f) == mul(f, b) and mul(a, t) == mul(t, b)
                and mul(b, t) == mul(f, c) and mul(c, t) == mul(t, c),
            )
            for length in range(9):
                for w in product((0, 1), repeat=length):
                    p = identity
                    for bit in w:
                        p = mul(pair[bit], p)
                    checker.check(
                        f'geometric moment {lam} {reset_bit} {w}',
                        lam * sum(p[0]) == lam ** (length + 1),
                    )
                    count += 1
    checker.check('complete word coverage', count == 3066)
    segments = 0
    for reset_bit, strict_bit in product((0, 1), repeat=2):
        for k in range(1, 17):
            if (reset_bit, strict_bit) == (0, 0):
                selected = [2 ** (k + 1 - j) for j in range(k)]
                step_count = 1
            elif (reset_bit, strict_bit) == (0, 1):
                selected = [3**j * 4 ** (k - j) * 3 + 1 for j in range(k)]
                step_count = 2
            elif (reset_bit, strict_bit) == (1, 0):
                selected = [3**j * 4 ** (k - j) * 3 + 2 for j in range(k)]
                step_count = 2
            else:
                selected = [3**j * 2 ** (k + 1 - j) * 3 - 1 for j in range(k)]
                step_count = 1
            n = selected[0]
            valid = True
            for target in selected:
                valid = valid and n == target and n % 2 == strict_bit
                valid = valid and (n // 2) % 2 == reset_bit and n % 3 != 0 and n > 1
                for _ in range(step_count):
                    valid = valid and n > 1
                    n = shortcut(n)
            checker.check(f'finite segment {reset_bit} {strict_bit} {k}', valid)
            segments += 1
    checker.check('complete segment coverage', segments == 64)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
