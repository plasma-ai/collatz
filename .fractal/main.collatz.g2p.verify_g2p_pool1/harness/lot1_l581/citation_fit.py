#!/usr/bin/env python3
"""Exact finite convention check for L581's use of L325(c)/L326(iii)."""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction


def shortcut(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def odd_prefix(seed: int, max_steps: int, max_odd: int) -> tuple[list[int], list[int]]:
    x = seed
    time = 0
    odds: list[int] = []
    times: list[int] = []
    seen_odd: set[int] = set()
    while time <= max_steps and len(odds) < max_odd:
        if x % 2:
            if x in seen_odd:
                break
            seen_odd.add(x)
            odds.append(x)
            times.append(time)
        x = shortcut(x)
        time += 1
    return odds, times


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, nargs="+", required=True)
    parser.add_argument("--max-shortcut-steps", type=int, required=True)
    parser.add_argument("--max-odd", type=int, required=True)
    parser.add_argument("--minimum-distinct-odd", type=int, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not (1 <= args.max_shortcut_steps <= 5_000_000):
        raise SystemExit("max-shortcut-steps must lie in [1,5000000]")
    if not (2 <= args.max_odd <= 100_000):
        raise SystemExit("max-odd must lie in [2,100000]")

    # Frozen L326 certifies e^(1/3) < 1396/1000 = 349/250.  Substituting
    # that upper bound in the denominator gives a weaker rational lower bound.
    exp_upper = Fraction(349, 250)
    factor = Fraction(10, 9) * exp_upper
    total_prefixes = 0
    bridge_checks = 0
    bound_checks = 0
    omit_x0_mutation = None
    off_by_one_mutation = None

    for seed in args.seeds:
        odds, times = odd_prefix(seed, args.max_shortcut_steps, args.max_odd)
        print(
            "[DATA]",
            f"seed={seed}, distinct odd prefix={len(odds)},",
            f"shortcut time cap={args.max_shortcut_steps}",
        )
        if len(odds) < args.minimum_distinct_odd:
            print("[FAIL] distinct odd prefix below required attack floor", seed)
            return 1

        x0 = odds[0]
        t0 = times[0]
        product = Fraction(1)
        for q, xq in enumerate(odds):
            dt = times[q] - t0
            ratio = Fraction(3**q, 2**dt)
            if Fraction(xq) != Fraction(x0) * ratio * product:
                print("[FAIL] L325(c) factorization", seed, q)
                return 1
            bridge_checks += 1
            if q >= 1 and off_by_one_mutation is None:
                wrong_ratio = Fraction(3**q, 2 ** (dt + 1))
                if Fraction(xq) != Fraction(x0) * wrong_ratio * product:
                    off_by_one_mutation = (seed, q, dt)
            product *= 1 + Fraction(1, 3 * xq)

        for p in range(2, len(odds) + 1):
            j = max(range(p), key=lambda q: odds[q])
            peak = odds[j]
            if peak < 3 * p - 5:
                print("[FAIL] L326 peak floor", seed, p, j, peak)
                return 1
            ratio = Fraction(3**j, 2 ** (times[j] - t0))

            # Check
            # R_j >= (3p-5)/(x0*(10/9)*(349/250)*(3p-2)^(1/9))
            # without extracting a ninth root:
            scaled = ratio * x0 * factor / (3 * p - 5)
            if scaled**9 * (3 * p - 2) < 1:
                print("[FAIL] rational weakening of L326(iii)", seed, p, j)
                return 1
            bound_checks += 1

            # Omitting x0 is an invalid strengthening.  It must fail on at
            # least one sampled prefix, showing that this leg can go red.
            mutated = ratio * factor / (3 * p - 5)
            if mutated**9 * (3 * p - 2) < 1 and omit_x0_mutation is None:
                omit_x0_mutation = (seed, p, j)
        total_prefixes += len(odds)

    if off_by_one_mutation is None:
        print("[FAIL] shortcut-clock off-by-one mutation did not fire")
        return 1
    if omit_x0_mutation is None:
        print("[FAIL] omit-x0 mutation did not fire")
        return 1

    print(
        "[PASS] L325(c) shortcut-clock bridge:",
        f"{bridge_checks} exact odd-point checks across {len(args.seeds)} seeds",
    )
    print(
        "[PASS] L326(iii) rational lower-bound weakening:",
        f"{bound_checks} exact ninth-power checks",
    )
    print(
        "[PASS] clock mutation control fired:",
        f"(seed,q,dt)={off_by_one_mutation}",
    )
    print(
        "[PASS] dependency-hypothesis mutation fired:",
        f"omitting x0 fails at (seed,p,j)={omit_x0_mutation}",
    )
    print("OVERALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

