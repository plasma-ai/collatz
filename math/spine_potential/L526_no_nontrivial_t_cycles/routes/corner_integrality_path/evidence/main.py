#!/usr/bin/env python3
"""Weakest-joint probe for the corner-window end-to-end map on L526.

This script re-proves nothing: every constant below is displayed in a
cited row's statement, and the probe checks that the seams between the
held links compose as the map claims.  Five seam checks (six recorded
booleans -- the price bracket emits two):

1. the exponent dictionary across L227/L229 -- (K, A) = (q', p') with
   A = K + L, to the last digit;
2. L230's closing price X* inside two of its printed brackets
   (the 2^73.8676 enclosure, the 7.30x ratio against the floor 2^71);
3. the L229 window's printed upper end outward-rounds the price
   (x_min <= X*, the printed 1.723356e22 an outward rounding of X*);
4. the map-convention seam -- L2's shortcut T and the W92 rows'
   shortcut C are the same function, implemented as independent code
   paths (branch versus algebraic) and checked pointwise on a range
   and at the trivial cycle {1, 2} the kill statement keeps;
5. L2's cycle equation reproduces the trivial cycle exactly
   (x_0 (2^n - 3^k) = rho_n at x_0 = 1, n = 2, k = 1, q_1 = 0).

Runtime: seconds; integers only; standard library only; deterministic;
exit 0 iff every seam check passes.  Writes output/results.json.  A
failure is a defect in the map, never in the cited rows.
"""

from __future__ import annotations

import json
from pathlib import Path


# Displayed constants, each named by the row that displays it.
Q_PRIME = 205632218873398596256          # L227: q' = q_43
P_PRIME = 325919355854421968365          # L229: (K, K+L) = (q', p')
L_STEPS = 120287136981023372109          # L229: hence L
X_STAR = 17233559145553948757361         # L230: the closing price


def shortcut_t(x: int) -> int:
    """L2's displayed map: T(x) = x/2 (x even), (3x+1)/2 (x odd)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def shortcut_c(n: int) -> int:
    """The W92 rows' displayed map, taken algebraically: with p = n mod 2,
    C(n) = (3^p n + p)/2 -- one formula, no branch, so the two
    implementations are independent code paths for the seam check."""
    p = n % 2
    return (3**p * n + p) // 2


def main() -> int:
    checks: dict[str, bool] = {}

    # 1. The exponent dictionary composes: A = K + L at the corner cell.
    checks["exponent_dictionary"] = Q_PRIME + L_STEPS == P_PRIME

    # 2. The closing price sits inside its printed brackets.
    #    2^73.8676 <= X* < 2^73.8677 (both endpoints of the printed
    #    4-decimal exponent), checked as integer power comparisons.
    checks["price_log2_enclosure"] = (
        2**738676 <= X_STAR**10000 < 2**738677
    )
    #    7.30x the floor 2^71: the printed ratio certified to round to
    #    7.30 at two decimals.
    checks["price_floor_ratio"] = (
        7295 * 2**71 <= 1000 * X_STAR < 7305 * 2**71
    )

    # 3. The window's printed upper end outward-rounds the price: the
    #    printed 1.723356e22 is an outward rounding of X* at seven
    #    significant digits.
    checks["window_upper_rounds_price"] = (
        17233550000000000000000 < X_STAR <= 17233560000000000000000
    )

    # 4. The map-convention seam: T and C are the same function.
    checks["map_convention_seam"] = all(
        shortcut_t(n) == shortcut_c(n) for n in range(1, 100001)
    ) and shortcut_t(shortcut_t(1)) == 1 and shortcut_t(shortcut_t(2)) == 2

    # 5. L2's cycle equation at the trivial cycle: x_0 = 1, period
    #    n = 2, k = 1 odd step at position q_1 = 0, so
    #    x_0 (2^n - 3^k) = rho_n = 3^(k-1) 2^(q_1).
    x0, n, k, q1 = 1, 2, 1, 0
    rho = 3 ** (k - 1) * 2**q1
    checks["cycle_equation_trivial"] = x0 * (2**n - 3**k) == rho

    out_dir = Path(__file__).parent / "output"
    out_dir.mkdir(exist_ok=True)
    results = {"checks": checks, "all_pass": all(checks.values())}
    (out_dir / "results.json").write_text(json.dumps(results, indent=2) + "\n")

    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    print("all seams compose" if results["all_pass"] else "SEAM FAILURE")
    return 0 if results["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
