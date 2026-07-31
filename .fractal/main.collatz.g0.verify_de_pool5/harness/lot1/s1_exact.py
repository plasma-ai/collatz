#!/usr/bin/env python3
"""Independent exact attack on Candidate Lemma S1."""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from functools import lru_cache

from exact_common import (
    Log2Oracle,
    abs_interval,
    coefficients,
    continuants,
    decimal_enclosure,
    interval_sub,
    ladder,
    rounds_to,
)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control", choices=["x_constant_1"], help="plant a false strengthening"
    )
    args = parser.parse_args()

    failures: list[str] = []

    def check(name: str, condition: bool, detail: str = ""):
        tag = "PASS" if condition else "FAIL"
        print(f"[{tag}] {name}" + (f" — {detail}" if detail else ""))
        if not condition:
            failures.append(name)

    digits, p, q, alpha, cf_terms = ladder(14)
    expected = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]
    check(
        "atanh interval independently certifies a_0..a_14",
        digits == expected,
        f"terms={cf_terms}, digits={digits}",
    )
    A, B, _ = coefficients(digits, p, q, 13)
    K = continuants(A, B, 13)
    oracle = Log2Oracle()
    pairs = [(r, j) for j in range(2, 14) for r in range(j - 1)]

    @lru_cache(maxsize=None)
    def matching_sum(r: int, j: int, n: int) -> int:
        if n > j:
            return 1
        total = A[n] * matching_sum(r, j, n + 1)
        if n < j:
            total += B[n + 1] * matching_sum(r, j, n + 2)
        return total

    recurrence_agrees = True
    lower_ok = True
    upper_ok = True
    ratio_ok = True
    first_problem = None
    for r, j in pairs:
        matched = matching_sum(r, j, r + 2)
        if matched != K[r][j]:
            recurrence_agrees = False
            first_problem = first_problem or (r, j, "matching-vs-recurrence")
        prod_a_weight = 1
        digit_product = 1
        for n in range(r + 2, j + 1):
            prod_a_weight *= A[n]
            digit_product *= digits[n]
        if matched < prod_a_weight:
            lower_ok = False
            first_problem = first_problem or (r, j, "empty matching lower edge")
        upper_factor = Fraction(1)
        for n in range(r + 3, j + 1):
            upper_factor *= 1 + Fraction(B[n], A[n - 1] * A[n])
        if Fraction(matched, prod_a_weight) > upper_factor:
            upper_ok = False
            first_problem = first_problem or (r, j, "subset-product upper edge")
        m = j - r
        if not (
            digit_product * q[r + 1]
            <= q[j]
            <= (1 << (m - 1)) * digit_product * q[r + 1]
        ):
            ratio_ok = False
            first_problem = first_problem or (r, j, "q-ratio")

    check(
        "recursive matching enumeration equals the stated K recurrence",
        recurrence_agrees,
        f"pairs={len(pairs)}, first_problem={first_problem}",
    )
    check("empty matching gives prod A <= K", lower_ok)
    check("all edge subsets dominate the matching sum", upper_ok)
    check("P <= q_j/q_(r+1) <= 2^(m-1)P", ratio_ok)

    x_constant = 1 if args.control == "x_constant_1" else 8
    x_ok = True
    x_witness = None
    for n in range(3, 14):
        if (
            B[n] * digits[n - 1] * digits[n]
            > x_constant * A[n - 1] * A[n]
        ):
            x_ok = False
            x_witness = x_witness or n
    check(
        f"x_n <= {x_constant}/(a_(n-1)a_n), n=3..13",
        x_ok,
        f"first failing n={x_witness}" if x_witness else "",
    )

    window_ok = True
    window_witness = None
    residuals = {}
    for r, j in pairs:
        m = j - r
        eps = Fraction(4, q[r + 1]) + Fraction(4, q[r + 2])
        lk = oracle.integer(K[r][j])
        lq = oracle.ratio(q[j], q[r + 1])
        lower_rhs_max = (
            p[j] - p[r + 1] + lq[1] - (m - 1) - eps
        )
        upper_rhs_min = (
            p[j]
            - p[r + 1]
            + lq[0]
            + 2 * alpha[0] * max(0, m - 2)
            + eps
        )
        if not (lk[0] >= lower_rhs_max and lk[1] <= upper_rhs_min):
            window_ok = False
            window_witness = window_witness or (r, j)
        central = (
            Fraction(p[j] - p[r + 1]) + lq[0],
            Fraction(p[j] - p[r + 1]) + lq[1],
        )
        residuals[(r, j)] = abs_interval(interval_sub(lk, central))
    check(
        "S1 logarithmic window by directed rational enclosures",
        window_ok,
        f"pairs={len(pairs)}, first failing pair={window_witness}",
    )

    claimed_worst = (11, 13)
    worst_interval = residuals[claimed_worst]
    unique_worst = all(
        pair == claimed_worst or worst_interval[0] > value[1]
        for pair, value in residuals.items()
    )
    check(
        "claimed maximum residual occurs uniquely at (11,13)",
        unique_worst,
        f"certified residual={decimal_enclosure(worst_interval, 7)}",
    )
    check(
        "claimed residual rounds to 0.7769 bits",
        rounds_to(worst_interval, Fraction(7769, 10000), 4),
        decimal_enclosure(worst_interval, 7),
    )

    # Attack the page's separate horizon consequence exactly.  Its author
    # checker only tests the weaker floating condition |E_s-alpha*s|<1.
    words = {0: (1,), 1: (2,)}
    for j in range(2, 14):
        words[j] = words[j - 1] * digits[j] + words[j - 2]
    word_shape_ok = all(
        len(words[j]) == q[j] and sum(words[j]) == p[j]
        for j in range(14)
    )
    prefix_ok = all(
        words[j][: q[j - 1]] == words[j - 1] for j in range(2, 14)
    )
    discrepancy_ok = True
    discrepancy_witness = None
    seams = 0
    for j in range(2, 14):
        height = 0
        for s, letter in enumerate(words[j][:-1], start=1):
            height += letter
            seams += 1
            # alpha-2 < E_s-alpha*s < alpha-1 is equivalent to
            # alpha(s+1) < E_s+2 and E_s+1 < alpha(s+1).
            if not (
                alpha[1] * (s + 1) < height + 2
                and height + 1 < alpha[0] * (s + 1)
            ):
                discrepancy_ok = False
                discrepancy_witness = discrepancy_witness or (j, s, height)
    check("standard-word length/height identities through j=13", word_shape_ok)
    check("standard-word prefix property through j=13", prefix_ok)
    check(
        "exact horizon discrepancy alpha-2 < E_s-alpha*s < alpha-1",
        discrepancy_ok,
        f"seams={seams}, first failing seam={discrepancy_witness}",
    )

    print(
        "ARITHMETIC MODEL: Python integers/Fraction; CF and logarithms "
        "certified by directed rational atanh bounds; no floats."
    )
    print(f"SUMMARY: pairs={len(pairs)}, failures={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
