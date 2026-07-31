#!/usr/bin/env python3
"""Reverse-Bellman reproduction using explicit recurrence iteration."""

from __future__ import annotations

import argparse
from functools import lru_cache

import mpmath as mp

K = 205632218873398596256
A = 325919355854421968365
T0 = 11235001691093021257301


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--control", action="store_true")
    args = parser.parse_args()
    if not args.root:
        raise AssertionError("explicit extraction root required")

    mp.mp.dps = 160
    delta = mp.log(3, 2)
    d = A * mp.log(2) - K * mp.log(3)  # exactly ln(1+1/Theta)
    theta = 1 / mp.expm1(d)
    y = mp.mpf(2) ** 84 - 1
    ws = mp.mpf(84)
    eps = mp.mpf(2) ** -70

    @lru_cache(maxsize=None)
    def score_ws(length: int) -> mp.mpf:
        return score(ws, length, eps)

    def score(start: mp.mpf, length: int, slack: mp.mpf) -> mp.mpf:
        """Sum explicit W_{i+1}=delta*W_i-1+slack, no cap formula."""
        current = start
        total = mp.mpf(0)
        for _ in range(length):
            total += current
            current = delta * current - 1 + slack
        return total

    @lru_cache(maxsize=None)
    def reverse_best(total: int, runs: int) -> mp.mpf:
        """Max score over partitions, choosing the last run first."""
        if runs == 1:
            return score_ws(total)
        return max(
            reverse_best(total - last, runs - 1) + score_ws(last)
            for last in range(1, total - runs + 2)
        )

    def scan(m: int) -> tuple[bool, mp.mpf, int]:
        worst = mp.mpf("-inf")
        worst_nu = -1
        broad_xcap = m / d
        if y < broad_xcap:
            raise AssertionError("Y does not exceed the broad minimum cap")
        for nu in range(1, m + 1):
            den = d - mp.mpf(m - nu) / y
            xcap = broad_xcap if den <= 0 else min(broad_xcap, mp.mpf(nu) / den)
            w1 = min(ws, mp.log(xcap + 1, 2))
            if nu == 1:
                value = score(w1, m, eps)
            else:
                value = max(
                    score(w1, first, eps) + reverse_best(m - first, nu - 1)
                    for first in range(1, m - nu + 2)
                )
            ratio = value / K
            if ratio > worst:
                worst, worst_nu = ratio, nu
        return worst < 1, worst, worst_nu

    verdicts = {m: scan(m) for m in range(1, 94)}
    expected = all(verdicts[m][0] for m in range(1, 92))
    expected = expected and not verdicts[92][0] and not verdicts[93][0]
    if args.control:
        # Deliberately reverse the boundary verdict: this must make the leg fail.
        expected = expected and verdicts[92][0]
    if not expected:
        print("FAIL reverse allocation verdict/control")
        print(f"  m=91 {verdicts[91]}; m=92 {verdicts[92]}; m=93 {verdicts[93]}")
        return 1

    w_floor = mp.log(T0 + 1, 2)
    s92 = score(w_floor, 92, mp.mpf(0))
    s91 = score(w_floor, 91, mp.mpf(0))
    zero = score(mp.mpf(0), 92, mp.mpf(0))
    one = score(mp.mpf(1), 92, mp.mpf(0))
    threshold = (K - zero) / (one - zero)
    deficit = w_floor - threshold
    if not (s92 / K > 1 and s91 / K < 1):
        print("FAIL saturation boundary")
        return 1
    if not (mp.mpf("49.4043") < threshold < mp.mpf("49.4045")):
        print("FAIL threshold")
        return 1
    if not (mp.mpf("23.845") < deficit < mp.mpf("23.847")):
        print("FAIL deficit")
        return 1

    print("PASS reverse_allocation")
    for m in (1, 90, 91, 92, 93):
        excluded, ratio, nu = verdicts[m]
        print(f"  m={m}: excluded={excluded} worst={mp.nstr(ratio, 14)} nu={nu}")
    print(f"  saturation cap92/K={mp.nstr(s92/K, 14)} cap91/K={mp.nstr(s91/K, 14)}")
    print(f"  threshold={mp.nstr(threshold, 14)} floor={mp.nstr(w_floor, 14)} deficit={mp.nstr(deficit, 14)}")
    print("  disjoint route: explicit recurrence + reverse-last-part Bellman + mpmath")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

