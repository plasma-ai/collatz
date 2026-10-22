"""Exact controls for small-span Bernstein pricing and a punctured period.

Default and --quick run the same fixed checks. All mathematical inputs are
constants or explicit formulas below. No word census, linear solver, lattice
reduction, cached output, or external witness is used. The general price and
unbounded-family assertions are proved on the owning pages.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb, factorial

from tools import Checker, evidence_parser


def multiply(left: list[int], right: list[int]) -> list[int]:
    """Multiply polynomials in increasing coefficient order."""
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                result[i + j] += a * b
    return result


def subtract(left: list[int], right: list[int]) -> list[int]:
    """Subtract with zero extension."""
    size = max(len(left), len(right))
    return [
        (left[i] if i < len(left) else 0) - (right[i] if i < len(right) else 0)
        for i in range(size)
    ]


def bernstein(poly: list[int], degree: int) -> list[int]:
    """Return the exact coordinates in z^j(1-2z)^(degree-j)."""
    return [
        sum(
            poly[i] * comb(degree - i, j - i) * 2 ** (j - i)
            for i in range(min(j + 1, len(poly)))
        )
        for j in range(degree + 1)
    ]


def evaluate(poly: list[int], point: Fraction) -> Fraction:
    """Evaluate a polynomial over the rationals."""
    result = Fraction(0)
    for value in reversed(poly):
        result = result * point + value
    return result


def coefficients(bits: list[int]) -> list[int]:
    """Construct the binary-ratio coefficient word."""
    result = [1]
    for bit in bits:
        result.append(result[-1] << bit)
    return result


def integral(poly: list[int]) -> Fraction:
    """Integrate exactly from zero to one half."""
    return sum(
        (Fraction(a, (i + 1) * 2 ** (i + 1)) for i, a in enumerate(poly)), Fraction(0)
    )


def gcd_degree(left: list[int], right: list[int]) -> int:
    """Compute the degree of the rational polynomial gcd."""
    a, b = list(map(Fraction, left)), list(map(Fraction, right))
    for poly in (a, b):
        while poly and not poly[-1]:
            poly.pop()
    while b:
        remainder = a[:]
        while len(remainder) >= len(b):
            shift = len(remainder) - len(b)
            scale = remainder[-1] / b[-1]
            for j, value in enumerate(b):
                remainder[shift + j] -= scale * value
            while remainder and not remainder[-1]:
                remainder.pop()
        a, b = b, remainder
    return len(a) - 1


def determinant(matrix: list[list[int]]) -> int:
    """Compute the tiny minors used in the stated finite controls."""
    if not matrix:
        return 1
    return sum(
        (-1) ** j * value * determinant([row[:j] + row[j + 1 :] for row in matrix[1:]])
        for j, value in enumerate(matrix[0])
    )


def difference(values: list[Fraction], start: int, order: int) -> Fraction:
    """Compute one exact forward difference."""
    return sum(
        (
            (-1) ** (order - i) * comb(order, i) * values[start + i]
            for i in range(order + 1)
        ),
        Fraction(0),
    )


def pair_and_span_controls(checks: Checker) -> None:
    """Check the integral separator and pricing in one-, two-, three-row spans."""
    c = [1, 1, 1, 2, 2, 2, 4, 8, 16, 32, 32]
    degree, count = 6, len(c)
    bad = [
        ([-7, 67, -53, -116, -42, -162, -120], [-7, 74, -120, -56, 0, 0, 112]),
        ([-5, 52, -82, -7, -30, -84, -14], [-5, 57, -134, 80, -80, 80, 0]),
    ]
    good = ([0, 1, -1, -1, 0, -2, -2], [0, 1, -2, 0, 0, 0, 0])
    for index, (p, q) in enumerate([*bad, good]):
        checks.check(
            f'row {index}: order-11 contact',
            not any(subtract(multiply(q, c), p)[:count]),
        )
        if index < 2:
            checks.check(f'row {index}: zero integral', integral(q) == 0)
            checks.check(f'row {index}: polynomial primitive', gcd_degree(p, q) == 0)
    checks.check(
        'denominators have no common root', gcd_degree(bad[0][1], bad[1][1]) == 0
    )
    expected = [0] * 11 + [-192, 1568]
    checks.check(
        'formal determinant',
        subtract(multiply(bad[0][0], bad[1][1]), multiply(bad[1][0], bad[0][1]))
        == expected,
    )
    checks.check(
        'positive row coordinates',
        bernstein(good[1], degree) == [0, 1, 8, 24, 32, 16, 0],
    )
    weights = [
        Fraction(
            factorial(j) * factorial(degree - j), 2 ** (j + 1) * factorial(degree + 1)
        )
        for j in range(degree + 1)
    ]
    checks.check('integral dual is strictly positive', min(weights) > 0)
    for index, (_, q) in enumerate([*bad, good]):
        checks.check(
            f'row {index}: Bernstein integral identity',
            integral(q)
            == sum(a * b for a, b in zip(weights, bernstein(q, degree), strict=True)),
        )
    mixed = [
        tuple(
            [a + sign * b for a, b in zip(g, x, strict=True)]
            for g, x in zip(good, bad[0], strict=True)
        )
        for sign in (1, -1)
    ]
    for rows in ([good], mixed, [*bad, good]):
        size = len(rows)
        columns = [bernstein(q, degree) for _, q in rows]
        matrix = [list(row) for row in zip(*columns, strict=True)]
        c0 = max(abs(x) for row in rows for poly in row for x in poly)
        checks.check(
            f'span {size}: full column rank',
            any(
                determinant([matrix[j] for j in indices])
                for indices in combinations(range(degree + 1), size)
            ),
        )
        feasible = 0
        for indices in combinations(range(degree + 1), size - 1):
            active = [matrix[j] for j in indices]
            vector = [
                (-1) ** j * determinant([row[:j] + row[j + 1 :] for row in active])
                for j in range(size)
            ]
            beta = [
                sum(x * y for x, y in zip(row, vector, strict=True)) for row in matrix
            ]
            if max(beta) <= 0:
                vector, beta = [-x for x in vector], [-x for x in beta]
            if min(beta) < 0 or not max(beta):
                continue
            feasible += 1
            pair = [
                [
                    sum(vector[i] * rows[i][part][j] for i in range(size))
                    for j in range(degree + 1)
                ]
                for part in (0, 1)
            ]
            checks.check(
                f'span {size}/{indices}: selected row price',
                max(abs(x) for poly in pair for x in poly)
                <= factorial(size) * c0**size * 3 ** (degree * (size - 1)),
            )
            checks.check(
                f'span {size}/{indices}: selected row contact',
                not any(subtract(multiply(pair[1], c), pair[0])[:count]),
            )
        checks.check(f'span {size}: a feasible minor ray exists', feasible > 0)
    mutated = bad[0][1][:]
    mutated[0] += 1
    checks.check(
        'coefficient mutation breaks contact',
        any(subtract(multiply(mutated, c), bad[0][0])[:count]),
    )
    difference_controls(checks, c, degree, [*bad, good])


def difference_controls(
    checks: Checker, c: list[int], degree: int, rows: list[tuple[list[int], list[int]]]
) -> None:
    """Check the matrix identity, Newton identity, and formal substitution."""
    a = [Fraction(x, 2**i) for i, x in enumerate(c)]
    rank_bound = len(c) - degree - 1
    for s in range(1, rank_bound + 1):
        for t in range(degree + 1):
            column = sum(comb(t, i) * (-2) ** i * c[s + t - i] for i in range(t + 1))
            checks.check(
                f'difference matrix {s}/{t}',
                column == 2 ** (s + t) * difference(a, s, t),
            )
    v = [(-1) ** s * (s + 1) for s in range(rank_bound)]
    f = [
        sum(v[s - 1] * a[s + i] for s in range(1, rank_bound + 1))
        for i in range(degree + 1)
    ]
    g = [difference(f, 0, j) for j in range(degree + 1)]
    for i in range(degree + 1):
        for j in range(degree + 1 - i):
            checks.check(
                f'Newton identity {i}/{j}',
                difference(f, i, j) == sum(comb(i, t) * g[j + t] for t in range(i + 1)),
            )
    transformed = [1] + [
        sum(comb(n - 1, i - 1) * (-2) ** (n - i) * c[i] for i in range(1, n + 1))
        for n in range(1, len(c))
    ]
    for index, (p, q) in enumerate(rows):
        checks.check(
            f'Mobius contact {index}',
            not any(
                subtract(
                    multiply(bernstein(q, degree), transformed), bernstein(p, degree)
                )[: len(c)]
            ),
        )


def punctured_period(checks: Checker) -> None:
    """Check one explicit infinite-family formula on fixed boundary parameters."""
    for h in [*range(2, 13), 32, 64]:
        bits = [0] * (2 * h) + [1] * (2 * h) + [0] * (2 * h) + [1] * (2 * h - 1)
        bits[3 * h] = 0
        c = coefficients(bits)
        t = [0] * (3 * h)
        t[0], t[h - 1], t[2 * h - 1], t[3 * h - 1] = (
            1,
            -(1 << (h - 1)),
            1,
            -(1 << (h - 1)),
        )
        q = multiply([1, -1], t)
        product = multiply(q, c)
        degree, count = 5 * h, 8 * h
        p = product[: degree + 1]
        checks.check(
            f'puncture {h}: full contact', not any(product[degree + 1 : count])
        )
        checks.check(f'puncture {h}: actual degree', len(q) - 1 == 3 * h and q[-1] != 0)
        checks.check(
            f'puncture {h}: integer height',
            max(abs(x) for x in p + q) <= 2 ** (3 * h + 1),
        )
        checks.check(
            f'puncture {h}: cone at denominator degree', min(bernstein(q, 3 * h)) >= 0
        )
        checks.check(
            f'puncture {h}: cone at row degree', min(bernstein(q, degree)) >= 0
        )
        for cut in range(8):
            shorter = count - cut
            if shorter > degree:
                checks.check(
                    f'puncture {h}/{cut}: truncated contact',
                    not any(subtract(multiply(q, c[:shorter]), p)[:shorter]),
                )
                checks.check(
                    f'puncture {h}/{cut}: degree slack', 8 * degree <= 5 * shorter + 40
                )
        for depth in (6, 17):
            denominator = 3**depth
            point = Fraction(1 << (denominator.bit_length() - 3), denominator)
            norm = sum((Fraction(abs(x), 2**j) for j, x in enumerate(q)), Fraction(0))
            checks.check(
                f'puncture {h}/{depth}: actual q interval',
                Fraction(1, 8) < point < Fraction(1, 4),
            )
            checks.check(
                f'puncture {h}/{depth}: relative width',
                evaluate(q, point) >= norm / 4**degree,
            )
        bits[3 * h] = 1
        unpunctured = coefficients(bits)
        checks.check(
            f'puncture {h}: changing the word breaks this contact',
            any(multiply(q, unpunctured)[degree + 1 : count]),
        )


def repeated_block(checks: Checker) -> None:
    """Check the stated binomial extraction on three fixed periodic inputs."""
    for case, period in enumerate(([0], [1], [0, 0, 1, 1, 0, 1])):
        count, degree = 24, 15
        bits = [period[i % len(period)] for i in range(count - 1)]
        c = coefficients(bits)
        i, j = 0, len(period)
        scale = c[j + 1] // c[i + 1]
        q = [0] * (degree + 1)
        q[degree - j], q[degree - i] = 1, -scale
        product = multiply(q, c)
        checks.check(f'repeat {case}: contact', not any(product[degree + 1 : count]))
        checks.check(f'repeat {case}: nonnegative cone', min(bernstein(q, degree)) >= 0)


def main() -> int:
    """Run all fixed exact checks, also under Python optimization."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    pair_and_span_controls(checks)
    punctured_period(checks)
    repeated_block(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
