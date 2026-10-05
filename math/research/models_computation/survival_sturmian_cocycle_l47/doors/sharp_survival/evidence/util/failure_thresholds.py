"""Exact extremal first-failure thresholds from the minimal positive word."""

from __future__ import annotations

from fractions import Fraction


def maximal_failure_thresholds(limit: int) -> tuple[list[Fraction], list[int]]:
    """Return the cumulative threshold maxima and earliest maximizing lengths.

    The theorem in arithmetic.md proves extremality. This is its O(limit)
    arithmetic-step recurrence, with exact powers deciding boundary jumps.
    """
    maxima = [Fraction()]
    witnesses = [0]
    power_two = power_three = 1
    carry = 0
    for length in range(1, limit + 1):
        power_two *= 2
        next_maximum = maxima[-1]
        next_witness = witnesses[-1]
        if power_three <= power_two:
            failure_threshold = Fraction(carry, power_two - power_three)
            if failure_threshold > next_maximum or next_witness == 0:
                next_maximum = failure_threshold
                next_witness = length
            carry = 3 * carry + power_two // 2
            power_three *= 3
        maxima.append(next_maximum)
        witnesses.append(next_witness)
    return maxima, witnesses
