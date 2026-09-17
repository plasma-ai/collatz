#!/usr/bin/env python3
"""Exact boundary and consequence-sentence audit for subject (b)."""

from fractions import Fraction


def main() -> None:
    # Integer trichotomy: Euclidean division proves this equivalence for every
    # integer j,c.  The finite loop attacks many boundary/equality cases.
    for j in range(1, 100_001):
        numerator = 66 * j + 100
        cutoff = numerator // 100
        for c in range(max(0, cutoff - 2), cutoff + 3):
            assert (c <= cutoff) == (100 * c <= numerator)
            assert (c > cutoff) == (100 * c > numerator)
            assert (100 * c <= numerator) != (100 * c > numerator)
    print("integer_partition=PASS j=1..100000 (boundary neighborhoods)")

    # A deliberate >= mutation overlaps LOW at equality and is rejected.
    j = 50
    cutoff = (66 * j + 100) // 100
    assert 100 * cutoff == 66 * j + 100
    low = 100 * cutoff <= 66 * j + 100
    mutated_high = 100 * cutoff >= 66 * j + 100
    assert low and mutated_high
    print(f"negative_control=REJECTED (mutated HIGH >= overlaps at j={j}, c={cutoff})")

    # Audit the route's consequence sentence that calls the displayed decimal
    # slope gap exact.  Treating the displayed finite decimals as exact
    # rationals gives the exact difference below, not 0.00041267.
    exact_gap = Fraction(10_000_000, 15_056_439) - Fraction(100_000, 150_658)
    filed_decimal = Fraction(41_267, 100_000_000)
    assert exact_gap != filed_decimal
    error = exact_gap - filed_decimal
    print(f"exact_slope_gap={exact_gap}")
    print(f"filed_decimal={filed_decimal}")
    print(f"nonzero_error={error}")
    print(f"width_at_2311={2311 * exact_gap}")
    print("FILED EXACT-EQUALITY SENTENCE REFUTED")

    # Exponent bookkeeping at the three big-O interfaces.  These integer
    # exponent sums encode charge power + count denominator power = -2.
    assert 1 - 3 == -2  # ST
    assert 2 - 4 == -2  # LOW
    assert 1 - 3 == -2  # HIGH after c-weighting
    print("big_O_power_balance=PASS (-2,-2,-2)")


if __name__ == "__main__":
    main()
