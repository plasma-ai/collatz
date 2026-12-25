"""Check the one-point bilateral Hankel constants and finite identities.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14513_bilateral_hankel_determinants/evidence/main.py

Allow a few seconds with the standard library and repository harness.
Use exact integers and fractions. Both modes enclose the series and test
the three supporting lines. Check the filtered recurrence and minimum
Taylor costs through order six, or three with --quick. The general
determinant estimates and asymptotic conclusions are proved on paper.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import permutations
from math import prod

from tools import Checker, evidence_parser


def squares(step: int, offset: int) -> tuple[Fraction, Fraction]:
    """Enclose the sum of inverse squares on one arithmetic progression."""
    n = 256
    total = sum(Fraction(1, (step * i + offset) ** 2) for i in range(n))
    # The two tail bounds telescope from the first omitted midpoint.
    x = n + Fraction(offset, step) - Fraction(1, 2)
    lower = total + (1 / x - 1 / (12 * x**3)) / step**2
    return lower, lower + 7 / (240 * step**2 * x**5)


def tangent(
    checker: Checker, z: tuple[Fraction, Fraction], params: tuple[int, int, int]
) -> tuple[Fraction, Fraction, Fraction]:
    """Check a supporting line specified in thousandths and return E, S, upper R."""
    tau, c, u = (Fraction(v, 1000) for v in params)
    b = tau + c
    h = (1 - tau) / 2
    degree = Fraction(1, 6) + 2 * h**2 + c * b**2 / 4
    base = degree - h**2 + (h - c) ** 3 / 3 - Fraction(1, 54) + c**3 / 6
    lower = base - (1 + c) ** 3 * z[1]
    upper = base - (1 + c) ** 3 * z[0]

    gain = degree - ((2 - tau) ** 3 - (2 * u - tau) ** 3) / 12
    gain += (u**2 * (u - b) - u * c**2) / 2
    slope = ((2 * u - tau) ** 2 + 3 * u**2 - 2 * b * u - c**2) / 2
    end = gain + slope * (1 - u)
    # The second derivative is increasing. The zero branch ends just before b.
    checker.check(
        f'support at {u} for tau={tau}, c={c}',
        0 <= tau
        and 0 <= c <= h
        and b < u <= 1
        and 0 < lower < upper
        and 7 * b >= 3 * tau + c
        and slope > 0
        and end < slope * (1 - b),
    )
    return end, slope, upper


def check_constants(checker: Checker) -> None:
    """Use the adverse endpoint of each enclosure for the strict inequalities."""
    p, q = squares(3, 2)
    r, s = squares(1, 1)
    z = p / (6 * s), q / (6 * r)
    checker.check(
        'series Z',
        Fraction('0.034492831445') < z[0] < z[1] < Fraction('0.034492831446'),
    )

    end, _, upper = tangent(checker, z, (287, 52, 1000))
    checker.check('field threshold', end > Fraction('3.05471925') * upper)
    checker.check('degree through three', end > 3 * Fraction('1.01823') * upper)

    end, slope, upper = tangent(checker, z, (275, 56, 995))
    margin = end - 3 * upper
    checker.check('cubic margin at lambda one', margin > 0)
    checker.check('root height', 3 * slope < 580 * margin)
    checker.check('polynomial length at infinity', slope + margin < 195 * margin)
    checker.check('polynomial length at finite places', slope + 2 * margin < 196 * margin)

    end, slope, upper = tangent(checker, z, (0, 115, 815))
    checker.check('binary logarithm of three', 3**306 < 2**485)
    margin = end - Fraction(485, 306) * upper
    checker.check('fixed ramp', 0 < slope < Fraction('5.380005') * margin)


def check_recurrence(checker: Checker, n: int) -> None:
    """Solve on both sides of index -1, then apply the backward shifts directly."""
    failures = []
    for q, alpha in ((Fraction(2), Fraction(-2)), (Fraction(3, 2), Fraction(2))):
        for x, y in ((1, 0), (0, 1)):
            values = {-1: Fraction(x)}
            for k in range(2 * n - 1):
                values[k] = q**k * values[k - 1] + alpha**k * y
            for k in range(-1, -2 * n - 2, -1):
                values[k - 1] = (values[k] - alpha**k * y) / q**k
            for length in range(n + 1):
                weight = alpha * q**length
                filtered = {
                    k: v - weight * values[k - 1]
                    for k, v in values.items()
                    if k - 1 in values
                }
                for k in range(-n, 2 * n - 1):
                    rhs = q**k * (values[k - 1] - alpha / q * values[k - 2])
                    if filtered[k] != rhs:
                        failures.append((q, alpha, x, y, length, k))
                values = filtered
    checker.check('bilateral recurrence', not failures, str(failures[:1]))


def tri(k: int) -> int:
    """Return the triangular polynomial, including at negative indices."""
    return k * (k + 1) // 2


def check_columns(checker: Checker, n: int) -> None:
    """Test individual tail terms with a nonunit alpha, M=n-1 and L=1."""
    q, alpha = Fraction(3, 2), Fraction(2)
    failures = []
    for s in range(1, n + 2):
        values = {
            r: alpha ** (r + s) * q ** (-r * s - tri(s)) for r in range(-n, n)
        }
        for j in range(n):
            weight = alpha * q ** (-j)
            values = {
                k: v - weight * values[k - 1]
                for k, v in values.items()
                if k - 1 in values
            }
            factor = prod(1 - q ** (s - t) for t in range(j + 1))
            for i in range(n):
                r = i + j - (n - 1)
                power = alpha ** (i + j - (n - 1) + s)
                if values[r] != power * q ** (-r * s - tri(s)) * factor:
                    failures.append((s, i, j))
    checker.check('column powers and vanishing terms', not failures, str(failures[:1]))


def check_costs(checker: Checker, limit: int) -> None:
    """Minimize over permutations and choices of the m tail rows."""
    count = 0
    failures = []
    for n in range(1, limit + 1):
        for shift in range(n + 1):
            for length in range(n - shift + 1):
                cut = shift + length
                offset = tri(length - 1)
                degree = [0]
                costs = {}
                for i in range(n):
                    k = 2 * i - shift
                    d = tri(k) + length * max(0, length - 1 - k)
                    degree.append(degree[-1] + d)
                    for j in range(n):
                        k = i + j - shift
                        tail = min(
                            (i - cut) * s + tri(s) + tri(j) - offset
                            for s in range(j + 1, n + 2)
                        )
                        derivative = -max(
                            tri(k - a - t) + a * length - tri(a) - tri(t)
                            for a in range(length + 1)
                            for t in range(j + 1)
                        )
                        costs[i, j] = derivative, tail - derivative

                # For a fixed permutation the m cheapest changes give m tail rows.
                minima = {}
                for perm in permutations(range(n)):
                    entries = [costs[i, j] for i, j in enumerate(perm)]
                    total = sum(cost for cost, _ in entries)
                    minima[0] = min(minima.get(0, total), total)
                    for m, change in enumerate(sorted(v for _, v in entries), 1):
                        total += change
                        minima[m] = min(minima.get(m, total), total)
                for m in range(cut, n + 1):
                    gain = degree[m] + tri(m) * (m - cut) - m * offset
                    if minima[m] != gain - degree[n]:
                        failures.append((n, shift, length, m))
                    count += 1
    checker.check('Taylor cost comparisons', count == (34 if limit == 3 else 209))
    checker.check('minimum Taylor costs', not failures, str(failures[:1]))


def main() -> int:
    """Check all constants in both modes and report the finite order limit."""
    args = evidence_parser('Check the bilateral Hankel estimates.').parse_args()
    checker = Checker()
    limit = 3 if args.quick else 6
    print(f'Filtered recurrence and Taylor costs through order {limit}')
    check_constants(checker)
    check_recurrence(checker, limit)
    check_columns(checker, limit)
    check_costs(checker, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
