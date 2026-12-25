"""Check the multipoint Tschakaloff bounds and alternating runs.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14515_multipoint_tschakaloff_bounds/evidence/main.py

Allow a few seconds with the standard library and repository harness.
Use integers and fractions for the four thresholds, the exponent 38,
the derivative costs, column cancellations and binary residues. The
--quick flag reduces the finite grids but retains all scalar checks.
The general determinant and approximation bounds are proved on paper.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import prod

from tools import Checker, evidence_parser


def squares(step: int, offset: int) -> tuple[Fraction, Fraction]:
    """Enclose the inverse square sum by trapezoid and midpoint tails."""
    n = 80
    total = sum(Fraction(1, (step * i + offset) ** 2) for i in range(n))
    x = step * n + offset
    lower = total + Fraction(1, step * x) + Fraction(1, 2 * x**2)
    upper = total + Fraction(2, step * (2 * x - step))
    return lower, upper


def check_tangent(checker: Checker, tau: Fraction, upper: Fraction) -> None:
    """Check the supporting line and the strict margin for the two points."""
    u = Fraction(39, 40)
    gain = Fraction(7, 8) * u**3 - Fraction(5, 4) * tau * u**2 + tau**2 * u / 2
    slope = Fraction(21, 8) * u**2 - Fraction(5, 2) * tau * u + tau**2 / 2
    end = gain + slope * (1 - u)
    checker.check(
        'support at 39/40',
        2 * tau < u < 1
        and end < slope * (1 - 2 * tau)
        and slope == Fraction(16348621, 8000000)
        and end == Fraction(20341, 31250),
    )
    checker.check('binary logarithm of three', 3**306 < 2**485)
    margin = end - Fraction(485, 306) * upper
    checker.check('exponent 38', 0 < slope / 38 < Fraction(5385, 100000) < margin)


def check_costs(checker: Checker, s: int, tau: Fraction, c: Fraction, n: int) -> None:
    """Compare the four derivative costs on a grid split at the effective shift."""
    rho = tau + s * c
    grid = [rho * i / n for i in range(n)]
    grid.extend(rho + (1 - rho) * i / n for i in range(n + 1))
    failures = []
    count = 0
    for x, y in product(grid, repeat=2):
        costs = [
            -((x + y - a - b) ** 2) / 2 + b**2 / (2 * s) - offset
            for a, offset in ((tau, 0), (rho, s * c**2 / 2))
            for b in (Fraction(0), y)
        ]
        lower = costs[0]
        if x + y / s < rho:
            lower = min(lower, costs[-1])
        if min(costs) < lower:
            failures.append((x, y))
        count += 1
    checker.check(
        f'derivative costs for s={s}, tau={tau}, c={c}',
        count == (2 * n + 1) ** 2 and not failures,
        str(failures[:1]),
    )


def check_constants(checker: Checker, n: int) -> None:
    """Enclose R for every applicable point count at the four parameter pairs."""
    j_lower, j_upper = (6 * value for value in squares(1, 1))
    for s, shift, length, bound in (
        (2, 193, 0, '1.73180'),
        (2, 162, 14, '1.73233'),
        (3, 135, 0, '1.43504'),
        (3, 116, 6, '1.43514'),
    ):
        tau = Fraction(shift, 1000)
        c = Fraction(length, 1000)
        h = (1 - tau) / (s + 1)
        w = (2 * tau + (s + 1) * c) / 4
        degree = Fraction(2, 3) - tau + tau**2 / 2 + s * c * w**2
        beta = (s + 1) * (h**2 / 2 - s * (h - c) ** 3 / 6)
        tail = Fraction(2 * s + 1, 6 * s**2) - (tau + s * c) / (2 * s) - s * c**2 / 2
        checker.check(
            f'parameters s={s}, tau={tau}, c={c}',
            tau >= 0 and 0 <= c <= h <= Fraction(1, 2) and s * (tau + s * c) <= 1,
        )
        # Enclose the better row contribution before adding the columns.
        p, q = squares(s + 2, s + 1)
        shifted_lower = (1 + s * c) ** 3 * p / j_upper - s * c**3 / 6
        shifted_upper = (1 + s * c) ** 3 * q / j_lower - s * c**3 / 6
        for m in range(1, s + 1):
            a, b = squares(m + 2, s + 1)
            r, t = squares(m + 2, s + 2)
            lower = degree - beta - max(b / j_lower, shifted_upper) - t / j_lower
            upper = degree - beta - max(a / j_upper, shifted_lower) - r / j_upper
            checker.check(
                f'W/R > {bound} for m={m}',
                0 < lower < upper and degree + tail > Fraction(bound) * upper,
            )
            if s == m == 2 and c == 0:
                check_tangent(checker, tau, upper)
        check_costs(checker, s, tau, c, n)


def check_columns(checker: Checker, limit: int) -> None:
    """Apply the filters directly to each point derivative in a single tail term."""
    q = Fraction(3, 2)
    failures = []
    count = 0
    for orders in ((2,), (1, 1), (3,), (2, 1), (1, 1, 1)):
        points = list(zip((Fraction(2), Fraction(-1), Fraction(5)), orders))
        for alpha, order in points:
            for sigma, r in product(range(order), range(1, limit + 2)):
                # Leave room on the left for two row levels and all column levels.
                start = -3 - sum(orders) * (2 + limit)
                values = {
                    k: prod(k + r - i for i in range(sigma))
                    * alpha ** (k + r - sigma)
                    * q ** (-k * r - r * (r + 1) // 2)
                    for k in range(start, 4)
                }
                for level in (0, 1, *range(-1, -limit - 1, -1)):
                    for point, multiplicity in points:
                        weight = point * q**level
                        for _ in range(multiplicity):
                            values = {
                                k: v - weight * values[k - 1]
                                for k, v in values.items()
                                if k - 1 in values
                            }
                    if level < 0:
                        zero = all(values[k] == 0 for k in range(-3, 4))
                        if zero != (r <= -level):
                            failures.append((orders, alpha, sigma, r, level))
                        count += 1
    checker.check('column tests', count == 13 * (limit + 1) * limit)
    checker.check('tail cancellations', not failures, str(failures[:1]))


def series(q: Fraction, alpha: Fraction) -> Fraction:
    """Sum the first five terms of the Tschakaloff series."""
    return sum((alpha**j / q ** (j * (j + 1) // 2) for j in range(5)), Fraction(0))


def matches(start: Fraction, bits: str) -> bool:
    """Read shortcut parities from the predicted residue of the start."""
    modulus = 2 ** len(bits)
    x = start.numerator * pow(start.denominator, -1, modulus) % modulus
    for bit in bits:
        if x % 2 != int(bit):
            return False
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return True


def check_runs(checker: Checker, limit: int) -> None:
    """Prepend every word through length four and compare exact parities."""
    t = Fraction(2, 3)
    lengths = range(1, limit + 1)
    prefixes = [bin(i)[3:] for i in range(1, 32)]
    failures = []
    count = 0
    for a, b, g, h in product(lengths, repeat=4):
        for d in range(1, 6):
            q = t ** (-2 * d)
            alpha = 2 ** (g + h) * t ** (a + b - d)
            x = -1 - (2**g - 1) * t**a * series(q, alpha)
            x -= 2**g * (2**h - 1) * t ** (a + b) * series(q, alpha * t**d)
            word = ''.join(
                '1' * (a + d * j) + '0' * g + '1' * (b + d * j) + '0' * h
                for j in range(5)
            )
            for prefix in prefixes:
                start = x
                for bit in reversed(prefix):
                    start = (2 * start - 1) / 3 if bit == '1' else 2 * start
                if not matches(start, prefix + word):
                    failures.append((a, b, d, g, h, prefix))
                count += 1
    checker.check('prefixed words', count == (2480 if limit == 2 else 39680))
    checker.check('alternating runs', not failures, str(failures[:1]))

    # Compare distinct splittings of the same total gap.
    determinants = []
    for total in range(2, 2 * limit + 1):
        rows = [(2**g - 1, 2**total - 2**g) for g in lengths if total - g in lengths]
        for (a, b), (c, d) in combinations(rows, 2):
            determinants.append(a * d - b * c)
    checker.check(
        'distinct gap splittings',
        len(determinants) == (1 if limit == 2 else 14) and max(determinants) < 0,
    )


def main() -> int:
    """Run all four parameter checks and report the finite ranges."""
    args = evidence_parser('Check the multipoint Tschakaloff estimates.').parse_args()
    checker = Checker()
    limit = 2 if args.quick else 4
    print(
        f'Cost grid with {10 * limit + 1} points per axis, column and run limit {limit}'
    )
    check_constants(checker, 5 * limit)
    check_columns(checker, limit)
    check_runs(checker, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
