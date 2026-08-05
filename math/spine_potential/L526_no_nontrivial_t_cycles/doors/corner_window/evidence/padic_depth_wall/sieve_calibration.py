#!/usr/bin/env python3
"""Calibrate the corner's local sieves on the cells that are structurally like it.

The corner cell is unreachable, but the cells where Delta = 2^A - 3^K is tiny
relative to 2^A -- the spine cells, the convergent cells of log2(3) -- are
reachable and have the same shape: a narrow size window x <= T = 3^K/Delta.

For each such cell this driver settles, exactly:
  * which x in [1, floor(T)] actually lie on a T-cycle at the cell (by orbit
    simulation, which Theorem P licenses as the exact membership test);
  * how much the 2-adic depth-h sieve (Theorem A', forward direction) excludes,
    at every depth h;
  * how much the 3-adic depth-m relation (Theorem Q, backward direction)
    excludes, by exhausting the admissible tails;
  * whether requiring head/tail CONSISTENCY -- both directions computing the
    same x -- excludes more than either direction alone.

The last question is the one that matters: the head and the tail sit at
opposite ends of a word of length A, so a pinch between them would not be a
forward simulation.  Standard library only.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path


def cells(max_a: int) -> list[tuple[int, int]]:
    """Cells (A, K) with 2^A > 3^K and a nonvacuous size window T >= 1."""
    out = []
    for a in range(1, max_a + 1):
        for k in range(1, a):
            delta = 2 ** a - 3 ** k
            if delta <= 0:
                continue
            if 3 ** k // delta >= 1:
                out.append((a, k))
    return out


def orbit(x: int, steps: int) -> tuple[tuple[int, ...], int]:
    """Shortcut orbit: returns the odd-step times below `steps`, and T^steps(x)."""
    times, current = [], x
    for time in range(steps):
        if current % 2:
            times.append(time)
            current = (3 * current + 1) // 2
        else:
            current //= 2
    return tuple(times), current


def peel_length(x: int, h: int) -> int:
    """Length of the twisted peel of -x mod 2^h (= odd steps before time h)."""
    modulus = 1 << h
    inverse = pow(3, -1, modulus)
    current = (-x) % modulus
    factor = 1
    count = 0
    while current:
        position = (current & -current).bit_length() - 1
        factor = factor * inverse % modulus
        current = (current - factor * (1 << position)) % modulus
        count += 1
    return count


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=Path(__file__).resolve().with_name("sieve_out"))
    parser.add_argument("--max-a", type=int, default=24)
    parser.add_argument("--control", choices=("cycle-count",), default=None,
                        help="mutate a claimed positive-control cycle; must exit 1")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    print("=== sieve calibration at the corner's reachable analogues ===")
    report = []
    for a, k in cells(args.max_a):
        delta = 2 ** a - 3 ** k
        t_floor = 3 ** k // delta
        candidates = [x for x in range(1, t_floor + 1) if x % 2]
        # Ground truth: which candidates actually close at this cell.
        cycles = []
        for x in candidates:
            times, back = orbit(x, a)
            if back == x and len(times) == k:
                carry = sum(3 ** (k - 1 - j) * 2 ** q for j, q in enumerate(times))
                assert carry == x * delta, (a, k, x)
                cycles.append(x)
        if args.control == "cycle-count" and (a, k) == (2, 1):
            cycles = [1001]

        # 2-adic sieve, every depth.  Admissible iff the peel to depth h uses
        # at most k odd steps and the remaining a-h steps can host the rest.
        two_adic = {}
        for h in range(1, a + 1):
            survivors = [x for x in candidates
                         if (lambda L: L <= k and k - L <= a - h)(peel_length(x, h))]
            two_adic[h] = len(survivors)

        # 3-adic relation, exhausted over admissible tails.  A closing word's
        # top m co-depths d_0 < ... < d_{m-1} <= a satisfy
        #   x == sum_i 3^i 2^{-d_i}  (mod 3^m).
        three_adic = {}
        reachable_sizes = {}
        for m in range(1, min(k, 8) + 1):
            modulus = 3 ** m
            reachable = set()
            for tail in itertools.combinations(range(1, a + 1), m):
                reachable.add(sum(3 ** i * pow(pow(2, d, modulus), -1, modulus)
                                  for i, d in enumerate(tail)) % modulus)
            survivors = [x for x in candidates if x % modulus in reachable]
            three_adic[m] = len(survivors)
            reachable_sizes[m] = [len(reachable), modulus]

        # Head/tail consistency: for each candidate, does SOME admissible tail
        # reproduce x mod 3^m while the 2-adic head at depth a admits it?
        m = k
        modulus = 3 ** m
        head_ok = {x for x in candidates
                   if (lambda L: L <= k and k - L <= 0)(peel_length(x, a))}
        reachable = set()
        for tail in itertools.combinations(range(1, a + 1), m):
            reachable.add(sum(3 ** i * pow(pow(2, d, modulus), -1, modulus)
                              for i, d in enumerate(tail)) % modulus)
        tail_ok = {x for x in candidates if x % modulus in reachable}
        both = head_ok & tail_ok

        row = {
            "cell": [a, k], "Delta": delta, "T_floor": t_floor,
            "odd_candidates": len(candidates), "actual_cycles": cycles,
            "two_adic_survivors_by_depth": two_adic,
            "three_adic_survivors_by_depth": three_adic,
            "reachable_size_vs_modulus": reachable_sizes,
            "head_only": len(head_ok), "tail_only": len(tail_ok),
            "head_and_tail": len(both),
            "consistency_beats_head_alone": len(both) < len(head_ok),
            "consistency_beats_BOTH_sides": len(both) < min(len(head_ok), len(tail_ok)),
        }
        report.append(row)
        print(f"[cell {a},{k}] Delta={delta} T={t_floor} "
              f"odd_candidates={len(candidates)} cycles={cycles} "
              f"2adic(h=a)={two_adic[a]} 3adic(m=k)={three_adic[min(k,8)]} "
              f"reach(m=k)={reachable_sizes[min(k,8)]} "
              f"head&tail={len(both)} synergy={row['consistency_beats_BOTH_sides']}")

    # Aggregate verdicts.
    head_exact = all(row["two_adic_survivors_by_depth"][row["cell"][0]]
                     == len(row["actual_cycles"]) for row in report)
    tail_exact = all(row["tail_only"] == len(row["actual_cycles"])
                     for row in report)
    tail_bites = [row["cell"] for row in report
                  if row["tail_only"] < row["odd_candidates"]]
    pinch_bites = [row["cell"] for row in report
                   if row["consistency_beats_BOTH_sides"]]
    print()
    print(f"cells={len(report)}")
    print(f"recorded (not gated): 2-adic sieve at h=a is exactly the cycle test on every cell: {head_exact}")
    print(f"cells where the 3-adic tail relation excludes anything: {tail_bites}")
    print(f"cells where head/tail consistency beats BOTH sides alone: {pinch_bites}")
    full = [row for row in report if row["cell"][1] <= 8]
    print("full-depth 3-adic: survivors vs actual cycles per cell: "
          + str([[row["cell"], row["three_adic_survivors_by_depth"][row["cell"][1]],
                  len(row["actual_cycles"])] for row in full
                 if row["cell"][1] in row["three_adic_survivors_by_depth"]]))
    expected_head_excess = {
        (a, k): n for (a, k), n in {((5, 3), 1), ((7, 4), 1), ((8, 5), 2)}
        if a <= args.max_a
    }
    observed_head_excess = {
        tuple(row["cell"]): row["head_only"] - len(row["actual_cycles"])
        for row in report
        if row["head_only"] != len(row["actual_cycles"])
    }
    expected_cycles = {
        (a, k): ([1] if (a, k) in {(2, 1), (4, 2)} else [])
        for a, k in cells(args.max_a)
    }
    observed_cycles = {tuple(row["cell"]): row["actual_cycles"] for row in report}
    checks = {
        "cell_inventory": len(report) == len(cells(args.max_a)),
        "published_15_cell_inventory": args.max_a != 24 or len(report) == 15,
        "positive_controls_and_no_other_cycles": observed_cycles == expected_cycles,
        "depth_A_false_survivors_exact": observed_head_excess == expected_head_excess,
        "depth_K_tail_equals_cycles": tail_exact,
        "head_tail_no_extra_synergy": pinch_bites == [],
    }
    status = "pass" if all(checks.values()) else "fail"
    for name, ok in checks.items():
        print(f"CHECK {name}: {'PASS' if ok else 'FAIL'}")
    (args.output_dir / "report.json").write_text(
        json.dumps({"cells": report, "two_adic_exact_at_h_eq_a": head_exact,
                    "three_adic_bites": tail_bites,
                    "consistency_bites": pinch_bites,
                    "checks": checks, "status": status}, indent=2) + "\n")
    print(f"status={status}")
    return 0 if status == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
