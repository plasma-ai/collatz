#!/usr/bin/env python3
"""Independent exact attack on Corollary D and its m=2 specialization."""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction

from exact_common import (
    Log2Oracle,
    coefficients,
    continuants,
    decimal_enclosure,
    ladder,
    nearest_integer_is,
    rounds_to,
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control", choices=["eps_cap_5"], help="plant a false strengthening"
    )
    args = parser.parse_args()
    failures: list[str] = []

    def check(name: str, condition: bool, detail: str = ""):
        tag = "PASS" if condition else "FAIL"
        print(f"[{tag}] {name}" + (f" — {detail}" if detail else ""))
        if not condition:
            failures.append(name)

    digits, p, q, alpha, cf_terms = ladder(14)
    A, B, _ = coefficients(digits, p, q, 13)
    K = continuants(A, B, 13)
    oracle = Log2Oracle()
    pairs = [(r, j) for j in range(2, 14) for r in range(j - 1)]

    lower_ok = upper_ok = True
    first_lower = first_upper = None
    saved = {}
    for r, j in pairs:
        m = j - r
        eps = Fraction(4, q[r + 1]) + Fraction(4, q[r + 2])
        b = p[r + 1] + p[r] - 2
        D = abs((1 << p[j]) - pow(3, q[j]))
        ld = oracle.integer(D)
        lk = oracle.integer(K[r][j])
        delta = (
            ld[0] - lk[1] - Fraction(b, 2),
            ld[1] - lk[0] - Fraction(b, 2),
        )

        lower_log = oracle.ratio(
            q[j] * (q[j] + q[j + 1]), q[r + 1]
        )
        lower_bound = (
            Fraction(p[r + 1] - p[r], 2)
            - lower_log[1]
            - 2 * alpha[1] * max(0, m - 2)
            - eps
            - Fraction(3, 100),
            Fraction(p[r + 1] - p[r], 2)
            - lower_log[0]
            - 2 * alpha[0] * max(0, m - 2)
            - eps
            - Fraction(3, 100),
        )
        upper_log = oracle.ratio(q[j] * q[j + 1], q[r + 1])
        upper_bound = (
            Fraction(p[r + 1] - p[r], 2)
            - upper_log[1]
            + (m - 1)
            + eps
            + Fraction(97, 100),
            Fraction(p[r + 1] - p[r], 2)
            - upper_log[0]
            + (m - 1)
            + eps
            + Fraction(97, 100),
        )
        if delta[0] < lower_bound[1]:
            lower_ok = False
            first_lower = first_lower or (r, j)
        if delta[1] > upper_bound[0]:
            upper_ok = False
            first_upper = first_upper or (r, j)
        saved[(r, j)] = (delta, lower_bound, upper_bound)

    check(
        "Corollary D lower bound on all 78 pairs",
        lower_ok,
        f"first failing pair={first_lower}",
    )
    check(
        "Corollary D symmetric upper bound on all 78 pairs",
        upper_ok,
        f"first failing pair={first_upper}",
    )

    eps_cap = Fraction(5) if args.control == "eps_cap_5" else Fraction(8)
    m2_ok = True
    eps_ok = True
    first_anchor = first_eps = None
    for j in range(2, 14):
        r = j - 2
        if K[r][j] != A[j]:
            m2_ok = False
            first_anchor = first_anchor or j
        eps = Fraction(4, q[j - 1]) + Fraction(4, q[j])
        if not eps < eps_cap:
            eps_ok = False
            first_eps = first_eps or (j, eps)
    check(
        "r=j-2 gives m=2, K=A_j, and (m-2)_+=0",
        m2_ok,
        f"first failing j={first_anchor}",
    )
    check(
        f"epsilon_(j-2) < {eps_cap}",
        eps_ok,
        f"first failing (j,epsilon)={first_eps}",
    )

    expected = {
        (6, 8): ("185.34", "186.01", 235, 229),
        (8, 10): ("11818.68", "11819.43", 14914, 14909),
        (8, 11): ("11813.41", "11817.12", 14912, 14906),
        (8, 12): ("11809.09", "11816.61", 14911, 14906),
        (8, 13): ("11799.99", "11810.03", 14903, 14898),
    }
    display_ok = True
    for pair, (bound_s, delta_s, window_n, threshold) in expected.items():
        delta, bound, _ = saved[pair]
        bound_expected = Fraction(bound_s)
        delta_expected = Fraction(delta_s)
        window = (2 * delta[0] / alpha[1], 2 * delta[1] / alpha[0])
        row_ok = (
            rounds_to(bound, bound_expected, 2)
            and rounds_to(delta, delta_expected, 2)
            and nearest_integer_is(window, window_n)
        )
        display_ok &= row_ok
        gap = (window[0] - threshold, window[1] - threshold)
        print(
            f"PAIR {pair}: bound={decimal_enclosure(bound, 4)}, "
            f"delta={decimal_enclosure(delta, 4)}, "
            f"2Delta/alpha={decimal_enclosure(window, 4)}, "
            f"window-threshold={decimal_enclosure(gap, 4)}, row_ok={row_ok}"
        )
    check(
        "five displayed bound/exact/window rows reproduce at stated rounding",
        display_ok,
    )

    print(
        "ARITHMETIC MODEL: Python integers/Fraction; every logarithm and "
        "alpha is a directed rational atanh enclosure; no floats."
    )
    print(f"SUMMARY: cf_terms={cf_terms}, pairs={len(pairs)}, failures={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
