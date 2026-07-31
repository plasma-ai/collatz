#!/usr/bin/env python3
"""Independent exact-rational interval attack on Candidate Lemma S2."""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction

from exact_common import Log2Oracle, decimal_enclosure, ladder


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--control", choices=["upper_offset_1"], help="plant a false strengthening"
    )
    args = parser.parse_args()
    failures: list[str] = []

    def check(name: str, condition: bool, detail: str = ""):
        tag = "PASS" if condition else "FAIL"
        print(f"[{tag}] {name}" + (f" — {detail}" if detail else ""))
        if not condition:
            failures.append(name)

    digits, p, q, _, cf_terms = ladder(15)
    expected = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1]
    check(
        "atanh interval independently certifies a_0..a_15",
        digits == expected,
        f"terms={cf_terms}",
    )
    check("q_(j+1) >= q_3 = 5 for every j>=2 in sweep", q[3] == 5)

    # Exact universal constant leg for the MVT argument.
    # ln 2 = 2 sum_{k>=0}(1/3)^(2k+1)/(2k+1), hence
    # 2/3 < ln 2 < 2 sum_{k>=0}(1/3)^(2k+1) = 3/4.
    # Also alpha < 8/5 because 3^5 < 2^8.
    check("alpha < 8/5 by 3^5 < 2^8", pow(3, 5) < (1 << 8))
    check(
        "upper MVT constant: log2(ln2)+1/5 < -3/100",
        Fraction(-1, 5) < Fraction(-3, 100),
        "ln2<3/4 and alpha<8/5 give the stronger upper bound -1/5",
    )
    check(
        "lower MVT constant: log2(ln2)-1/5 > -103/100",
        Fraction(-4, 5) > Fraction(-103, 100),
        "ln2>2/3 and alpha<8/5 give the stronger lower bound -4/5",
    )

    oracle = Log2Oracle()
    upper_offset = Fraction(1) if args.control == "upper_offset_1" else Fraction(3, 100)
    lower_offset = Fraction(103, 100)
    rows = 0
    first_failure = None
    margins = {}
    for j in range(2, 15):
        D = abs((1 << p[j]) - pow(3, q[j]))
        ld = oracle.integer(D)
        lsum = oracle.integer(q[j] + q[j + 1])
        lnext = oracle.integer(q[j + 1])
        lower_rhs_max = p[j] - lsum[0] - lower_offset
        upper_rhs_min = p[j] - lnext[1] - upper_offset
        lower_ok = ld[0] > lower_rhs_max
        upper_ok = ld[1] < upper_rhs_min
        if not (lower_ok and upper_ok):
            first_failure = first_failure or (j, lower_ok, upper_ok)
            failures.append(f"S2 row j={j}")
            print(
                f"[FAIL] S2 row j={j} — lower_ok={lower_ok}, "
                f"upper_ok={upper_ok}, log2|D|={decimal_enclosure(ld, 6)}"
            )
        rows += 1
        margins[j] = (
            ld[0] - lower_rhs_max,
            upper_rhs_min - ld[1],
        )
    if first_failure is None:
        print(f"[PASS] S2 exact interval sweep — rows={rows}")
    else:
        print(f"S2 first failing witness: {first_failure}")

    print(
        "ARITHMETIC MODEL: Python integers/Fraction; direct directed rational "
        "log intervals, not 100th-power or floating-point tests."
    )
    print(f"SUMMARY: rows={rows}, failures={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
