#!/usr/bin/env python3
"""Cell-first exhaustive check of the adjacent-swap tail minimum."""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction


def tail_budget(bits: tuple[int, ...], k: int, f: int) -> Fraction:
    """Budget of a tail; 1 is odd and 0 is even."""
    answer = Fraction(0)
    odd_before = f
    for offset, bit in enumerate(bits):
        if bit:
            odd_before += 1
        else:
            answer += Fraction(2 ** (k + offset), 3**odd_before)
    return answer


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()

    failures: list[str] = []
    cells = tails = swaps = 0

    for total_time in range(2, 13):
        for total_odds in range(1, min(6, total_time - 1) + 1):
            for k in range(0, min(4, total_time) + 1):
                for f in range(0, min(k, total_odds) + 1):
                    remaining_odds = total_odds - f
                    tail_length = total_time - k
                    if remaining_odds > tail_length:
                        continue
                    cells += 1
                    values: list[tuple[Fraction, tuple[int, ...]]] = []
                    for one_sites in itertools.combinations(
                        range(tail_length), remaining_odds
                    ):
                        one_set = set(one_sites)
                        bits = tuple(
                            1 if i in one_set else 0 for i in range(tail_length)
                        )
                        value = tail_budget(bits, k, f)
                        values.append((value, bits))
                        tails += 1

                        for i in range(tail_length - 1):
                            if bits[i : i + 2] != (0, 1):
                                continue
                            swapped = bits[:i] + (1, 0) + bits[i + 2 :]
                            before = tail_budget(bits, k, f)
                            after = tail_budget(swapped, k, f)
                            prior_odds = f + sum(bits[:i])
                            old_even = Fraction(2 ** (k + i), 3**prior_odds)
                            if after >= before or before - after != old_even / 3:
                                failures.append(
                                    "swap algebra:"
                                    f" A={total_time},K={total_odds},"
                                    f"k={k},f={f},tail={bits}"
                                )
                            swaps += 1

                    exponent = k + total_odds - f
                    if args.control:
                        exponent += 1
                    expected = Fraction(
                        2**total_time - 2**exponent, 3**total_odds
                    )
                    observed, minimizer = min(values)
                    odds_first = (1,) * remaining_odds + (0,) * (
                        tail_length - remaining_odds
                    )
                    if observed != expected or tail_budget(
                        odds_first, k, f
                    ) != expected:
                        failures.append(
                            "tail minimum:"
                            f" A={total_time},K={total_odds},"
                            f"k={k},f={f}, observed={observed},"
                            f" expected={expected}, minimizer={minimizer}"
                        )

    print(
        "L619 LEG2 swap/R_min:",
        f"{cells} feasible cells, {tails} tails, {swaps} adjacent swaps",
    )
    if failures:
        print("first failure:", failures[0])
        if args.control:
            print("CONTROL FLIPPED: R_min exponent shifted by +1")
        else:
            print("REAL LEG FAILED")
        return 1
    print("REAL LEG PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

