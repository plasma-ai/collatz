"""Exact carry and integer tests for the arbitrary-dimensional rank-one obstruction."""

from __future__ import annotations

from itertools import pairwise

from tools import Checker, evidence_parser

Matrix = list[list[int]]


def mul(a: Matrix, b: Matrix) -> Matrix:
    """Multiply integer matrices."""
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def mv(a: Matrix, v: list[int]) -> list[int]:
    """Apply an integer matrix to a column."""
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def outer(u: list[int], p: list[int]) -> Matrix:
    """Form the rank-one outer product."""
    return [[x * y for y in p] for x in u]


def main() -> int:
    """Test a family whose outer ternary maps have rank two."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    u, v = [1, 2, 1, 2], [2, 1, 2, 1]
    p, q = [1, 1, 0, 0], [0, 0, 1, 1]
    f, t = outer(u, p), outer(v, q)
    a = [1, 2, 3, 4]
    r = p
    aa0 = [[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0]]
    b0 = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]
    c0 = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]]
    for mu in [1, 18]:
        aa, b, c = [[[mu * x for x in row] for row in m] for m in [aa0, b0, c0]]
        checker.check(
            'all five matrices have positive row sums',
            all(sum(row) > 0 for m in [f, t, aa, b, c] for row in m),
        )
        for x, y, z, w in [
            (aa, f, f, aa),
            (b, f, t, aa),
            (c, f, f, b),
            (aa, t, t, b),
            (b, t, f, c),
            (c, t, t, c),
        ]:
            checker.check(
                'exact carry in rank-two-ternary example', mul(x, y) == mul(z, w)
            )
        boundaries = all(
            x >= y
            for lhs, rhs in [
                (mv(aa, a), mv(t, a)),
                (mv(b, a), mv(f, mv(f, a))),
                (mv(c, a), mv(t, mv(f, a))),
            ]
            for x, y in zip(lhs, rhs)
        )
        checker.check(
            'boundary condition distinguishes ternary scales', boundaries == (mu == 18)
        )
        even = [x - y for x, y in zip(mul([r], f)[0], r)]
        odd = [x - y for x, y in zip(mul([r], t)[0], mul([r], c)[0])]
        checker.check('even comparison is strict', min(even) >= 0 and max(even) > 0)
        checker.check(
            'odd comparison distinguishes ternary scales',
            (min(odd) >= 0 and max(odd) > 0) == (mu == 1),
        )
    for n in range(2, 128):
        bits = bin(n)[3:]
        state = a
        for bit in bits:
            state = mv(t if bit == '1' else f, state)
        coefficient = (7 if bits[0] == '1' else 3) * 3 ** (len(bits) - 1)
        expected = [coefficient * x for x in (v if bits[-1] == '1' else u)]
        checker.check('first and last bit normal form', state == expected)
    for k in range(2, 25):
        path = [3**j * 2 ** (k - j) - 1 for j in range(k + 1)]
        checker.check(
            'exact arbitrarily extensible odd segment',
            all(
                n >= 3 and n % 2 == 1 and target == (3 * n + 1) // 2
                for n, target in pairwise(path)
            ),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
