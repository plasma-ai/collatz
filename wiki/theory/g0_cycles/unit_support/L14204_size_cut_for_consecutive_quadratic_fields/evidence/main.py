"""Check the finite calculations for consecutive quadratic fields.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/unit_support/L14204_size_cut_for_consecutive_quadratic_fields/evidence/main.py
Allow a few seconds. Use --quick for the eight short tests and the 15
Hermite joins at h = 5, 7. Full mode also checks the polynomial identities
at 22 interpolation points. Both modes use integers and exact fractions,
the repository harness and no input files. The Pell argument, analytic
estimates and coverage of unbounded degrees require the paper proof.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import comb, lcm

from tools import Checker, evidence_parser


# Coefficients of P_0, P_3, P_h in increasing order, then A, B and e in (3)-(5).
SHORT = {
    (5, 4): ((8, 16), (-20, -55), (12, 39), F(-285, 16), 45, 6),
    (5, 6): (
        (-608, -3456, -3302),
        (1520, 6360, -2935),
        (-912, -2904, 2817),
        F(264885, 64),
        3360,
        14,
    ),
    (5, 7): (
        (43200, 126592, 67320),
        (-108000, -684250, -1534125),
        (64800, 557658, 1180035),
        F(-448875, 8),
        529770,
        17,
    ),
    (5, 8): (
        (7232, 19200, 9000),
        (-50000, -393750, -871875),
        (42768, 342630, 674325),
        F(-11390625, 512),
        31920,
        16,
    ),
    (7, 4): ((16, 40), (-28, -91), (12, 51), F(-777, 8), 126, 8),
    (7, 6): (
        (2368, 22080, 27820),
        (-4144, -32424, -13951),
        (1776, 10344, 4779),
        F(-2841825, 32),
        18480,
        17,
    ),
    (7, 7): (
        (338688, 817280, 292320),
        (-592704, -3383009, -9522366),
        (254016, 2565729, 6213564),
        F(18846135, 8),
        5683650,
        23,
    ),
    (7, 8): (
        (91648, 268800, 141120),
        (-117649, -453789, -1058841),
        (26001, 270459, 678699),
        F(-61261515, 64),
        -85470,
        21,
    ),
}


def binomial(m: int, j: int) -> F:
    """Extract degree j from (1+t)^(m+1) times (1+t)^(-1/2)."""
    return sum(
        (F(comb(m + 1, j - r) * comb(2 * r, r), (-4) ** r) for r in range(j + 1)),
        F(0),
    )


def row(h: int, p: int, j: int, degree: int) -> list[F]:
    """Form the undivided coefficient row M(p,j)."""
    return [
        binomial(0, j - r) * u ** (j - r + p) if r <= j else F(0)
        for u in (0, 3, h)
        for r in range(degree + 1)
    ]


def coefficients(h: int, p: int, end: int, vector: tuple[int, ...]) -> list[F]:
    """Expand the linear combination through the specified power of t."""
    degree = len(vector) // 3 - 1
    return [
        sum(a * b for a, b in zip(row(h, p, j, degree), vector, strict=True))
        for j in range(end + 1)
    ]


def check_short(checker: Checker, h: int, x: int) -> None:
    """Check cancellation, strict margins and every overlap in (5)."""
    previous = F(64 * x**3, h**2)
    for n, k, d in ((4, 1, F(64, h**2)), (6, 2, F(1)), (7, 1, F(100)), (8, 0, F(16))):
        p0, p3, ph, a, b, e = SHORT[h, n]
        vector = p0 + p3 + ph
        degree = 1 if n == 4 else 2
        size = sum(map(abs, vector))
        error = (
            F(2 * size * h ** (n + 1), x)
            + size * h ** (k + 2) / (d * x)
            + 4 * size * h**2 / (d**2 * x ** (n - 2 * k))
        )
        lower = d * x ** (n - k)
        upper = F(x ** (2 * n - 2 * degree - 1), 2 ** (2 * e))
        joined = lower == previous if n == 4 else lower < previous
        checker.check(
            f'Short test h={h}, n={n}',
            len(p0) == len(p3) == len(ph) == degree + 1
            and coefficients(h, 0, n, vector) == [0] * n + [a]
            and coefficients(h, 1, k, vector) == [0] * k + [2 * b]
            and abs(b) / d + error < abs(a)
            and abs(a) + abs(b) / d + error < 2**e
            and joined
            and previous < upper,
        )
        previous = upper

    target = max(16 * 5**8 * x**8, 256 * x**10) if h == 5 else 16 * 5**10 * x**10
    checker.check(
        f'Join to Hermite interpolation at h={h}',
        previous > target,
    )


def hermite(h: int, n: int) -> list[list[F]]:
    """Convolve the two inverse powers at each node in (6)."""
    m, r = divmod(n, 3)
    nodes = (0, 3, h)
    indices = [m if i <= r else m - 1 for i in range(3)]
    result = []
    for i, u in enumerate(nodes):
        v = indices[i]
        series = [F(1)] + [F(0)] * v
        for j, other in enumerate(nodes):
            if i == j:
                continue
            w = indices[j]
            factor = [
                F((-1) ** k * comb(w + k, k), (u - other) ** (w + k + 1))
                for k in range(v + 1)
            ]
            series = [
                sum(series[k - s] * factor[s] for s in range(k + 1))
                for k in range(v + 1)
            ]
        result.append([binomial(m, j) * series[v - j] for j in range(v + 1)])
    return result


def check_long(checker: Checker, h: int, x: int) -> None:
    """Check the denominators and (10) up to the three induction bases."""
    smaller = {8: 16200000, 10: 874800000, 12: 131220000000, 15: 787320000000000}
    orders = (8, *range(10, 21)) if h == 5 else (10, 11, 12)
    for n in orders:
        m = n // 3
        entries = hermite(h, n)
        actual = lcm(*(c.denominator for group in entries for c in group))
        denominator = 4**m * (3 * h * (h - 3)) ** (2 * m + 1)
        if h == 5 and n in smaller:
            denominator = smaller[n]
            checker.check(
                f'Least common denominator at h=5, n={n}', actual == denominator
            )

        b = abs(binomial(m, n))
        if h == 5 and n == 10:
            bounds = [
                sum(abs(c) * (x + u) ** (m - j) for j, c in enumerate(group))
                for u, group in zip((3, h), entries[1:], strict=True)
            ]
            checker.check(
                'Improved lower endpoint at h=5, n=10',
                entries[1][0] == F(-19, 69984)
                and entries[2][0] == F(9, 20000)
                and b == F(77, 262144)
                and 1024 * max(bounds) < x**3
                and 8 * (x + 6) ** 10 < 1024 * b * 256 * x**10,
            )

        q = 10 if n == 8 else n + 1
        next_cost = 256 if h == 5 and q == 10 else 16 * 5**q
        ratio = F(x ** (2 * n - 2 * m - 1 - q), 4 * denominator**2 * next_cost) / b**2
        checker.check(
            f'Hermite join h={h}, n={n} to {q}',
            denominator % actual == 0 and ratio > (3 if h == 5 else 5),
        )
    checker.check(
        f'Growth in increments of three at h={h}',
        x > (4 * (3 * h * (h - 3)) ** 2) ** 2 * 5**3,
    )


def determinant(matrix: list[list[F]]) -> F:
    """Eliminate below each pivot over the rationals, retaining the row sign."""
    value = F(1)
    for i, current in enumerate(matrix):
        if not current[i]:
            pivot = next((j for j in range(i + 1, len(matrix)) if matrix[j][i]), None)
            if pivot is None:
                return F(0)
            matrix[i], matrix[pivot] = matrix[pivot], current
            current = matrix[i]
            value = -value
        value *= current[i]
        for other in matrix[i + 1 :]:
            scale = other[i] / current[i]
            for j in range(i, len(matrix)):
                other[j] -= scale * current[j]
    return value


def check_polynomials(checker: Checker) -> None:
    """Test identities of degree at most 21 on 22 distinct integers."""
    fourth = []
    sixth = []
    seventh = []
    for h in range(22):
        vector = (4 * (h - 3), h**2 - 9, -4 * h, -h * (h + 6), 12, 3 * (2 * h + 3))
        a = F(-3 * h * (h - 3) * (h**2 - 3 * h + 9), 32)
        b = F(9 * h * (h - 3), 2)
        fourth.append(
            coefficients(h, 0, 4, vector) == [0] * 4 + [a]
            and coefficients(h, 1, 1, vector) == [0, 2 * b]
            and -a - b * F(h**2, 64) == F(3 * h * (h - 3) * (h - 6) ** 2, 128)
        )

        poly = h**6 - 9 * h**5 + 162 * h**4 - 837 * h**3 + 1458 * h**2 - 729 * h + 729
        if h in (5, 7):
            checker.check(f'Sextic at h={h}', poly == (17659 if h == 5 else 135325))
        for n in (6, 7):
            rows = [row(h, 0, j, 2) for j in range(n)]
            rows.extend(row(h, 1, j, 2) for j in range(8 - n))
            rows.append(row(h, 0, n, 2))
            if n == 6:
                expected = F(27 * h**3 * (h - 3) ** 3 * poly, 2**22)
                sixth.append(determinant(rows) == expected)
            else:
                factor = (h - 6) * (h + 3) * (2 * h - 3) * (h**2 - 3 * h + 9)
                expected = F(243 * h**5 * (h - 3) ** 5 * factor, 2**32)
                seventh.append(determinant(rows) == expected)

    for n, cases in ((4, fourth), (6, sixth), (7, seventh)):
        checker.check(
            f'Polynomial identities at n={n}, h=0 through 21',
            len(cases) == 22 and all(cases),
        )


def main() -> int:
    """Run all finite joins and, in full mode, the polynomial checks."""
    args = evidence_parser('Check size cuts for repeated pairs of fields.').parse_args()
    checker = Checker()
    for h, bits in ((5, 42), (7, 71)):
        check_short(checker, h, 2**bits)
        check_long(checker, h, 2**bits)
    if not args.quick:
        check_polynomials(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
