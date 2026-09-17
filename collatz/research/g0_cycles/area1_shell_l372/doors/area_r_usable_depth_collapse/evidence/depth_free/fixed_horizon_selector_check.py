#!/usr/bin/env python3
"""Exact constant audit for the fixed-horizon selector theorem."""

from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
from fractions import Fraction
from pathlib import Path


def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def geometric(gamma: Fraction, t: int) -> Fraction:
    return sum((gamma**i for i in range(t)), Fraction(0))


def continuant(digits: tuple[int, ...]) -> int:
    km2, km1 = 1, digits[0]
    for a in digits[1:]:
        km2, km1 = km1, a * km1 + km2
    return km1


def compute(mutation: str) -> dict:
    gamma = Fraction(133, 10)
    rows = []
    failures: list[str] = []
    for m in range(2, 9):
        sm1 = geometric(gamma, m - 1)
        sm = geometric(gamma, m)
        t = gamma ** (m - 1) + gamma**m - 1
        b = gamma * t
        canonical_c = 1 + 4 * (m - 2) + 9 * (sm1 + sm) + 12 * t
        c = canonical_c
        if mutation == "wrong_series" and m == 4:
            c -= 9 * gamma ** (m - 1)

        k = 5
        while not ((1 << k) > 8 * b and (1 << k) > 21 + 4 * c + 4 * b * k):
            k += 1
        if mutation == "undercut_k" and m == 3:
            k -= 1
        derivative_margin = Fraction(1 << k) - 8 * b
        endpoint_margin = Fraction(1 << k) - 21 - 4 * c - 4 * b * k

        j = m + 3
        while not (
            fib(j - m + 1) > (1 << k)
            and fib(j + 1) > (1 << (m + 1))
        ):
            j += 1
        rows.append(
            {
                "m": m,
                "T": str(t),
                "B": str(b),
                "C": str(c),
                "k": k,
                "J": j,
                "fib_index": j - m + 1,
                "fib_value": fib(j - m + 1),
                "derivative_margin": str(derivative_margin),
                "endpoint_margin": str(endpoint_margin),
            }
        )
        if derivative_margin <= 0:
            failures.append(f"m={m}: derivative margin")
        if endpoint_margin <= 0:
            failures.append(f"m={m}: endpoint margin")
        if c != canonical_c:
            failures.append(f"m={m}: geometric-series constant")
        if k > 5:
            previous = Fraction(1 << (k - 1)) - 21 - 4 * c - 4 * b * (k - 1)
            previous_derivative = Fraction(1 << (k - 1)) - 8 * b
            if previous > 0 and previous_derivative > 0:
                failures.append(f"m={m}: k not minimal")

    expected = {
        2: (Fraction(2516227, 1000), Fraction(120449, 50)),
        3: (Fraction(336294091, 10000), Fraction(16098367, 500)),
    }
    for m, (b, c) in expected.items():
        row = rows[m - 2]
        if Fraction(row["B"]) != b or Fraction(row["C"]) != c:
            failures.append(f"m={m}: specialization mismatch")

    tails = []
    for length in range(1, 6):
        for digits in itertools.product((1, 2), repeat=length):
            d = continuant(digits)
            g = math.gcd((1 << d) - 1, 3**d - 1)
            tails.append({"digits": list(digits), "d": d, "gcd": g})

    envelope_failures = []
    for m in range(2, 201):
        sm1 = geometric(gamma, m - 1)
        sm = geometric(gamma, m)
        t = gamma ** (m - 1) + gamma**m - 1
        b = gamma * t
        c = 1 + 4 * (m - 2) + 9 * (sm1 + sm) + 12 * t
        k = 4 * m + 10
        if not ((1 << k) > 8 * b and (1 << k) > 21 + 4 * c + 4 * b * k):
            envelope_failures.append(f"m={m}: k envelope")
        j = 7 * m + 15
        if not (
            fib(j - m + 1) > (1 << k)
            and fib(j + 1) > (1 << (m + 1))
        ):
            envelope_failures.append(f"m={m}: J envelope")
    failures.extend(envelope_failures)

    return {
        "status": "pass" if not failures else "fail",
        "mutation": mutation,
        "python": platform.python_version(),
        "arithmetic_model": "Python unbounded integers + Fraction; no floats",
        "rows": rows,
        "tail_rows": tails,
        "tail_rows_total": len(tails),
        "tail_rows_coprime": sum(row["gcd"] == 1 for row in tails),
        "envelope_range": [2, 200],
        "envelope_failures": envelope_failures,
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "fixed_horizon_selector_output.json",
    )
    parser.add_argument(
        "--mutation",
        choices=("none", "wrong_series", "undercut_k"),
        default="none",
    )
    args = parser.parse_args()
    result = compute(args.mutation)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
