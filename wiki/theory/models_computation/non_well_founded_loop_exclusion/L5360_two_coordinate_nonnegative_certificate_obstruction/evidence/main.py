"""Finite exact counterexample search for the singular carry classification."""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser

Number = Q | int
Matrix = tuple[Number, Number, Number, Number]
Vector = tuple[Number, Number]


def mul(a: Matrix, b: Matrix) -> Matrix:
    """Multiply two matrices stored in row-major order."""
    return (
        a[0] * b[0] + a[1] * b[2],
        a[0] * b[1] + a[1] * b[3],
        a[2] * b[0] + a[3] * b[2],
        a[2] * b[1] + a[3] * b[3],
    )


def mv(a: Matrix, v: Vector) -> Vector:
    """Apply a two by two matrix to a column."""
    return (a[0] * v[0] + a[1] * v[1], a[2] * v[0] + a[3] * v[1])


def det(a: Matrix) -> Number:
    """Compute the determinant exactly."""
    return a[0] * a[3] - a[1] * a[2]


def scalar(a: Matrix) -> bool:
    """Recognize a scalar matrix."""
    return a[1] == a[2] == 0 and a[0] == a[3]


def common_right(f: Matrix, t: Matrix, a: Matrix, b: Matrix, c: Matrix) -> bool:
    """Test the positive rank-one image vector used by the proof."""
    seed = f if det(f) == 0 else t if det(t) == 0 else a
    u = mv(seed, (1, 1))
    fu, tu, au, bu, cu = [mv(m, u) for m in (f, t, a, b, c)]
    return (
        fu == tu
        and au == bu == cu
        and fu[0] * u[1] == fu[1] * u[0]
        and au[0] * u[1] == au[1] * u[0]
    )


def carries(ms: list[Matrix] | tuple[Matrix, ...]) -> bool:
    """Check all six exact carries."""
    f, t, a, b, c = ms
    return all(
        mul(x, y) == mul(z, w)
        for x, y, z, w in [
            (a, f, f, a),
            (b, f, t, a),
            (c, f, f, b),
            (a, t, t, b),
            (b, t, f, c),
            (c, t, t, c),
        ]
    )


def main() -> int:
    """Exhaust the stated finite scope and test its exceptional forms."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    matrices = [
        m for m in product(range(3), repeat=4) if m[0] + m[1] > 0 and m[2] + m[3] > 0
    ]
    products = {(a, b): mul(a, b) for a in matrices for b in matrices}
    counts = Counter()
    for f, t in product(matrices, repeat=2):
        bs, cs = defaultdict(list), defaultdict(list)
        for b in matrices:
            bs[products[b, f], products[t, b]].append(b)
        for c in matrices:
            if products[c, t] == products[t, c]:
                cs[products[c, f], products[f, c]].append(c)
        for a in matrices:
            if det(f) * det(t) * det(a) != 0 or products[a, f] != products[f, a]:
                continue
            for b in bs[products[t, a], products[a, t]]:
                for c in cs[products[f, b], products[b, t]]:
                    common = common_right(f, t, a, b, c)
                    other = det(f) == det(t) == 0 and scalar(a) and a == c
                    checker.check(
                        'singular exact carry classification', common or other
                    )
                    counts['common' if common else 'rank_pair'] += 1
    checker.check(
        'exact finite classification counts', counts == {'common': 500, 'rank_pair': 4}
    )
    j = (Q(1, 2),) * 4
    p = (Q(0), Q(1), Q(1), Q(0))
    k = (Q(1, 3), Q(1, 3), Q(2, 3), Q(2, 3))
    v = (Q(2, 3), Q(2, 3), Q(1, 3), Q(1, 3))
    identity = (Q(1), Q(0), Q(0), Q(1))
    for ms in [(j, p, j, j, j), (p, j, j, j, j), (k, v, identity, p, identity)]:
        checker.check('rational singular family exact carries', carries(ms))
    checker.check(
        'apparent periodic family violates a carry', not carries((k, p, k, p, identity))
    )
    standard = [(2, 0, 0, 1), (2, 1, 0, 1), (3, 0, 0, 1), (3, 1, 0, 1), (3, 2, 0, 1)]
    checker.check('invertible unipotent carry example', carries(standard))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
