#!/usr/bin/env python3
"""Exact growth certificates for the w_FE/w_FS realization exclusions.

The universal implication is proved on the lead page (`_index.md`, section
"Neither named witness lies in the nonnegative-integer slice").  This driver
checks the displayed rational lower bounds and a slower-depth mutation; it is
a finite exact audit, conditional on that section's analytic premises.  The
optional positional argument is the JSON destination; the default is beside
this file.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def floor_log2(q: Fraction) -> int:
    assert q > 0
    n, d = q.numerator, q.denominator
    k = n.bit_length() - d.bit_length()
    if k >= 0:
        if n < (d << k):
            k -= 1
    elif (n << (-k)) < d:
        k -= 1
    lo = Fraction(1 << k) if k >= 0 else Fraction(1, 1 << (-k))
    hi = Fraction(1 << (k + 1)) if k + 1 >= 0 else Fraction(1, 1 << (-k - 1))
    assert lo <= q < hi
    return k


def fe_lower(q: int, depth: int) -> Fraction:
    # N < 144*q*2^q, P_N < 8/3, and S_N <= N/3.
    xhat_upper = Fraction(8, 3) * (1 + 48 * q * (1 << q))
    return Fraction((1 << depth) - 1, 1) / xhat_upper


def fs_lower(q: int, depth: int) -> Fraction:
    # N < (24q+80)2^q, P_N < 2, and S_N <= N/3.
    xhat_upper = 2 * (1 + Fraction((24 * q + 80) * (1 << q), 3))
    return Fraction((1 << depth) - 1, 1) / xhat_upper


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        default=str(HERE / "output" / "named_exclusion_report.json"),
        help="JSON report destination",
    )
    args = parser.parse_args()
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)

    qs = [1, 2, 4, 8, 16, 32, 64, 128]
    rows = []
    for q in qs:
        d = 6 * q + 24
        rows.append(
            {
                "q": q,
                "depth": d,
                "w_FE_floor_log2_realizer_lower_bound": floor_log2(fe_lower(q, d)),
                "w_FS_floor_log2_realizer_lower_bound": floor_log2(fs_lower(q, d)),
                "slow_depth_mutation_floor_log2": floor_log2(fe_lower(q, q + 24)),
            }
        )

    fe_values = [r["w_FE_floor_log2_realizer_lower_bound"] for r in rows]
    fs_values = [r["w_FS_floor_log2_realizer_lower_bound"] for r in rows]
    mutation = [r["slow_depth_mutation_floor_log2"] for r in rows]
    assert all(a < b for a, b in zip(fe_values, fe_values[1:]))
    assert all(a < b for a, b in zip(fs_values, fs_values[1:]))
    assert mutation[-1] < mutation[-2]
    assert pow(3, 5) < pow(2, 8)

    report = {
        "scope": (
            "finite exact audit of the analytic lower bounds; construction premises and "
            "unboundedness are proved on the lead page (_index.md, 'Neither named "
            "witness lies in the nonnegative-integer slice')"
        ),
        "arithmetic": "Python integers and fractions.Fraction only",
        "construction_inputs": {
            "w_FE": "depth=6q+24, N<144q2^q, 1<=P_j and P_start<8/3",
            "w_FS": "depth=6q+24, N<(24q+80)2^q, 1<=P_j and P_start<2",
        },
        "rows": rows,
        "mutation": {
            "change": "replace depth 6q+24 by q+24 while retaining the w_FE position bound",
            "named_predicate_failed": "the certified realizer lower bound no longer diverges",
            "last_two_floor_log2_values": mutation[-2:],
        },
        "integer_sign_certificate": {"3_pow_5_lt_2_pow_8": pow(3, 5) < pow(2, 8)},
        "verdict": (
            "finite audit passed: the displayed rational lower bounds hold and diverge "
            "on the audited rows; conditional on the lead page's analytic premises "
            "(construction and unboundedness), neither named construction word admits "
            "a nonnegative-integer realization"
        ),
        "checks": 4,
        "failures": 0,
    }
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        "PASS named_exclusion_driver families=2 depth_mutations=1 "
        "CHECKS=4 FAILURES=0"
    )


if __name__ == "__main__":
    main()
