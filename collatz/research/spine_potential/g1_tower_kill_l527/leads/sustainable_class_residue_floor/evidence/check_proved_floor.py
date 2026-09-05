#!/usr/bin/env python3
"""Exact bit-floor check of the rational fixed-t lower bound on census minima."""

from __future__ import annotations

import argparse
import json


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    args = ap.parse_args()
    data = json.load(open(args.input))
    checked = 0
    failures = []
    min_slack = None
    for row in data["rows"]:
        t, j, n = row["t"], row["j"], row["minimum"]
        denominator = 8 ** (t + 1) - 5 ** (t + 1)
        numerator = 3 * 5**t * (j - t)
        bit_floor = (n + 1).bit_length() - 1
        slack = bit_floor * denominator - numerator
        if slack < 0:
            failures.append([t, j, n, slack])
        min_slack = slack if min_slack is None else min(min_slack, slack)
        checked += 1
    out = {
        "rows_checked": checked,
        "failures": failures,
        "minimum_integer_bit_floor_slack": min_slack,
        "certificate": "(floor(log2(n+1)))*(8^(t+1)-5^(t+1)) >= 3*5^t*(j-t)",
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
