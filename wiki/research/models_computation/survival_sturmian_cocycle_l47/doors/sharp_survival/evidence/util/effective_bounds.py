"""Exact finite certificates consumed by effective_bounds.md.

The infinite conclusions use the displayed analytic bootstrap, not an
extrapolation of these finite ranges. All decisions here are rational or
integer. The largest DP runs through 4096 and keeps only its current row.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial

from tools import Checker


def weighted_prefix_counts(
    limit: int, zero_weight: int, one_weight: int
) -> tuple[list[int], list[int]]:
    """Sum products of letter weights over strict positive prefixes.

    A row is indexed by excess above ceil(log_3(2)*n). The boundary is
    computed using powers; no logarithm enters a survival decision.
    """
    counts = [1]
    boundaries = [0]
    row = [1]
    boundary = 0
    power_two = power_three = 1
    for _ in range(1, limit + 1):
        power_two *= 2
        old_boundary = boundary
        while power_three <= power_two:
            power_three *= 3
            boundary += 1
        next_row = [0] * (len(row) + 1)
        for excess, count in enumerate(row):
            next_row[excess] += zero_weight * count
            next_row[excess + 1] += one_weight * count
        row = next_row[boundary - old_boundary :]
        counts.append(sum(row))
        boundaries.append(boundary)
    return counts, boundaries


def terminal_sum(n: int, boundary: int, zero: int, one: int) -> int:
    """An unrestricted binomial tail with exact integer letter weights."""
    term = comb(n, boundary) * one**boundary * zero ** (n - boundary)
    total = term
    for a in range(boundary, n):
        term, remainder = divmod(term * (n - a) * one, (a + 1) * zero)
        if remainder:
            raise ArithmeticError('nonintegral binomial recurrence')
        total += term
    return total


def finite_log_sum(
    limit: int, boundaries: list[int], zero: int, one: int, rate: Fraction
) -> Fraction:
    """Upper bound on the logarithmic series using a lower rate bound."""
    return sum(
        (
            Fraction(terminal_sum(n, boundaries[n], zero, one), n) / rate**n
            for n in range(1, limit + 1)
        ),
        Fraction(),
    )


def bound_failures(counts: list[int], rate: Fraction, constant: int) -> list[int]:
    """Indices violating count <= constant * rate**n / n**(3/2).

    Squaring removes the square root. Both sides are nonnegative.
    """
    numerator_power = denominator_power = 1
    failed = []
    for n, count in enumerate(counts[1:], 1):
        numerator_power *= rate.numerator**2
        denominator_power *= rate.denominator**2
        if count**2 * n**3 * denominator_power > constant**2 * numerator_power:
            failed.append(n)
    return failed


def check_effective_bounds(
    checker: Checker, literal_layers: list[dict[int, int]]
) -> None:
    """Discharge every finite obligation of the two bootstrap certificates."""
    beta_low = Fraction(6309, 10000)
    beta_high = Fraction(631, 1000)
    rate = Fraction(1931, 1000)
    marked_rate = Fraction(28953, 12500)
    checker.check(
        'effective beta bracket by exact powers',
        3**6309 < 2**10000 and 2**1000 < 3**631,
    )
    checker.check(
        'entropy and marked entropy lower rates by integer powers',
        1000**2000 > 1931**1000 * 631**631 * 369**369
        and 4**631 * 1000**1000 * 12500**1000
        > 3**631 * 631**631 * 369**369 * 28953**1000,
    )

    variance_low = beta_high * (1 - beta_high)
    q_high = (1 - beta_low) / beta_low
    checker.check(
        'binomial logarithmic coefficient constants A=2 and A=4',
        4 * (1 - q_high) ** 2 * variance_low > Fraction(4, 25)
        and 16 * (1 - Fraction(4, 3) * q_high) ** 2 * variance_low > Fraction(4, 25),
    )
    checker.check(
        'elementary normalization and logarithm bounds',
        sum((Fraction(11, 12) ** j / factorial(j) for j in range(9)), Fraction())
        > Fraction(5, 2)
        and Fraction(56, 81) > Fraction(69, 100),
    )

    counts, boundaries = weighted_prefix_counts(1024, 1, 1)
    marked, marked_boundaries = weighted_prefix_counts(4096, 3, 4)
    reference_limit = min(len(literal_layers) - 1, 64)
    checker.check(
        f'effective DPs agree with literal weights at every level through {reference_limit}',
        all(
            counts[n] == sum(literal_layers[n].values())
            for n in range(reference_limit + 1)
        )
        and all(
            marked[n]
            == sum(c * 4**a * 3 ** (n - a) for a, c in literal_layers[n].items())
            for n in range(reference_limit + 1)
        ),
    )
    checker.check(
        'all finite upper bounds: 32 through 1024 and marked 128 through 4096',
        not bound_failures(counts, rate, 32)
        and not bound_failures(marked, 3 * marked_rate, 128),
    )
    checker.check(
        'finite certificates reject weakened constants 8 and marked 32',
        bool(bound_failures(counts, rate, 8))
        and bool(bound_failures(marked, 3 * marked_rate, 32)),
    )
    ordinary_sum = finite_log_sum(256, boundaries, 1, 1, rate)
    marked_sum = finite_log_sum(512, marked_boundaries, 3, 4, 3 * marked_rate)
    checker.check(
        'finite logarithmic sums: ordinary < 91/50 and marked < 12/5',
        ordinary_sum < Fraction(91, 50) and marked_sum < Fraction(12, 5),
    )
    checker.check(
        'tail and bootstrap rational margins',
        512 * Fraction(9, 25) ** 2 > 64
        and Fraction(91, 50) + Fraction(1, 4) == 3 * Fraction(69, 100)
        and Fraction(12, 5) + Fraction(9, 25) == 4 * Fraction(69, 100)
        and 16 * Fraction(3, 2) + Fraction(256, 32) == 32
        and 64 * Fraction(3, 2) + Fraction(2048, 64) == 128,
    )
    checker.check(
        'all-length rational floor guard',
        Fraction(193, 100) ** 46 > 512 * 1930**3,
    )
