"""Exact reduction and scope tests for the invertible carry obstruction.

Run from the repository root with uv run --no-sync python. Uses only exact
fractions and the shared Checker. These finite tests do not replace the
written spectral and averaging proof. Runtime is below one second.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser

Matrix = list[list[Q]]
Vector = list[Q]


def identity(d: int) -> Matrix:
    """Return the rational identity matrix."""
    return [[Q(i == j) for j in range(d)] for i in range(d)]


def multiply(a: Matrix, b: Matrix) -> Matrix:
    """Multiply two equally sized square matrices."""
    d = len(a)
    return [
        [sum(a[i][k] * b[k][j] for k in range(d)) for j in range(d)] for i in range(d)
    ]


def apply(a: Matrix, v: Vector) -> Vector:
    """Apply a matrix to a column vector."""
    return [sum(x * y for x, y in zip(row, v, strict=True)) for row in a]


def power(a: Matrix, n: int) -> Matrix:
    """Raise a matrix to a nonnegative integer power."""
    out = identity(len(a))
    while n:
        if n % 2:
            out = multiply(out, a)
        a = multiply(a, a)
        n //= 2
    return out


def inverse(a: Matrix) -> Matrix:
    """Invert over Q, rejecting singular input explicitly."""
    d = len(a)
    rows = [row[:] + identity(d)[i] for i, row in enumerate(a)]
    for j in range(d):
        pivot = next((i for i in range(j, d) if rows[i][j]), None)
        if pivot is None:
            raise ValueError('singular matrix')
        rows[j], rows[pivot] = rows[pivot], rows[j]
        divisor = rows[j][j]
        rows[j] = [v / divisor for v in rows[j]]
        for i in range(d):
            if i != j:
                factor = rows[i][j]
                rows[i] = [
                    x - factor * y for x, y in zip(rows[i], rows[j], strict=True)
                ]
    return [row[d:] for row in rows]


def carries(mats: list[Matrix]) -> bool:
    """Check the six identities in their stated composition convention."""
    f, t, a, b, c = mats
    pairs = [
        (a, f, f, a),
        (b, f, t, a),
        (c, f, f, b),
        (a, t, t, b),
        (b, t, f, c),
        (c, t, t, c),
    ]
    return all(multiply(x, y) == multiply(z, w) for x, y, z, w in pairs)


def state(n: int, f: Matrix, t: Matrix, a: Vector) -> Vector:
    """Evaluate the binary digits below the leading unit."""
    out = a[:]
    for bit in bin(n)[3:]:
        out = apply(f if bit == '0' else t, out)
    return out


def polynomial_digit(base: int, digit: int, degree: int) -> Matrix:
    """Represent z -> base*z+digit on powers 1,z,...,z^degree."""
    return [
        [
            Q(comb(i, j) * base**j * digit ** (i - j)) if j <= i else Q(0)
            for j in range(degree + 1)
        ]
        for i in range(degree + 1)
    ]


def residue_digit(base: int, digit: int, modulus: int) -> Matrix:
    """Push basis vectors through an affine map on finite residues."""
    return [
        [Q(i == (base * j + digit) % modulus) for j in range(modulus)]
        for i in range(modulus)
    ]


def digit_family(builder: Callable[[int, int], Matrix]) -> list[Matrix]:
    """Build the ordered binary and ternary digit family."""
    return [builder(2, 0), builder(2, 1), builder(3, 0), builder(3, 1), builder(3, 2)]


def check_invertible_family(name: str, mats: list[Matrix], checker: Checker) -> None:
    """Check algebra and finite canonical instances in an exact family."""
    f, t, a, b, c = mats
    d = len(f)
    checker.check(f'{name}: six exact carries', carries(mats))
    inverses = [inverse(mat) for mat in mats]
    checker.check(
        f'{name}: invertibility',
        all(
            multiply(mat, inv) == identity(d)
            for mat, inv in zip(mats, inverses, strict=True)
        ),
    )
    u = multiply(t, inverses[0])
    checker.check(
        f'{name}: doubling conjugacy',
        multiply(multiply(f, u), inverses[0]) == power(u, 2),
    )
    checker.check(
        f'{name}: tripling conjugacy',
        multiply(multiply(a, u), inverses[2]) == power(u, 3),
    )
    checker.check(
        f'{name}: remaining digit formulas',
        b == multiply(u, a) and c == multiply(power(u, 2), a),
    )
    start = [Q((-1) ** i * (i + 2)) for i in range(d)]
    valid = True
    for n in range(1, 129):
        k = n.bit_length() - 1
        direct = state(n, f, t, start)
        formula = apply(multiply(power(u, n - 2**k), power(f, k)), start)
        valid &= direct == formula
    checker.check(f'{name}: canonical-value formula on the stated finite range', valid)


def main() -> int:
    """Run exact first tests and boundary counterexamples."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    for degree in (1, 2):
        mats = digit_family(
            lambda base, digit, degree=degree: polynomial_digit(base, digit, degree)
        )
        check_invertible_family(f'polynomials of degree {degree}', mats, checker)
    mod5 = digit_family(lambda base, digit: residue_digit(base, digit, 5))
    check_invertible_family('residues modulo 5', mod5, checker)
    u5 = multiply(mod5[1], inverse(mod5[0]))
    checker.check(
        'finite residue factor has order exactly 5',
        power(u5, 5) == identity(5)
        and all(power(u5, j) != identity(5) for j in range(1, 5)),
    )

    rotation = [[Q(3, 5), Q(-4, 5)], [Q(4, 5), Q(3, 5)]]
    check_invertible_family(
        'rotating binary phase',
        [rotation, rotation, identity(2), identity(2), identity(2)],
        checker,
    )
    jordan = [[Q(1), Q(1)], [Q(0), Q(1)]]
    check_invertible_family(
        'binary-length Jordan term',
        [jordan, jordan, identity(2), identity(2), identity(2)],
        checker,
    )
    checker.check(
        'binary-length potential fails at 3 to 5',
        state(3, jordan, jordan, [Q(0), Q(1)])[0]
        < state(5, jordan, jordan, [Q(0), Q(1)])[0],
    )

    mod3 = digit_family(lambda base, digit: residue_digit(base, digit, 3))
    checker.check('singular residue family retains all carries', carries(mod3))
    checker.check(
        'singular ternary matrices have identical columns',
        all(
            all(mat[i][j] == mat[i][0] for j in range(3))
            for mat in mod3[2:]
            for i in range(3)
        ),
    )
    start = [Q(0), Q(1), Q(0)]
    checker.check(
        'residue family computes the divisor-of-3 indicator',
        all(
            state(n, mod3[0], mod3[1], start)[0] == Q(n % 3 == 0) for n in range(1, 129)
        ),
    )
    # The indicator is periodic modulo 3; T on its value depends only on
    # the source modulo 6. These six classes therefore exhaust the claim.
    checker.check(
        'singular weak potential on every residue/parity class',
        all(
            int(n % 3 == 0)
            >= int((n // 2 if n % 2 == 0 else (3 * n + 1) // 2) % 3 == 0)
            for n in range(1, 7)
        ),
    )
    checker.check(
        'singular weak potential is nonconstant',
        state(2, mod3[0], mod3[1], start)[0] != state(3, mod3[0], mod3[1], start)[0],
    )

    projection = [[Q(1), Q(0)], [Q(0), Q(0)]]
    checker.check(
        'singular projection also retains all carries', carries([projection] * 5)
    )
    checker.check(
        'projection has a genuine finite exceptional value',
        state(1, projection, projection, [Q(0), Q(-1)])[1] == -1
        and all(
            state(n, projection, projection, [Q(0), Q(-1)])[1] == 0
            for n in range(2, 129)
        ),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
