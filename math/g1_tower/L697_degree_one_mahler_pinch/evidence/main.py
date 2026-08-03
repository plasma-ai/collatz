#!/usr/bin/env python3
"""Exact finite checks for L697, the degree-one Mahler pinch.

The optional positional argument is the JSON destination; by default the
report is written to ``output/report.json`` beside this file.  The driver uses
only Python arbitrary-precision integers and exact Fractions.  Exit 0 means all
registered finite checks passed.  The quantified irrationality statement is
proved in ``../_proof.md`` rather than by sampling.
"""

from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path


CHECKS: list[dict[str, object]] = []


def check(name: str, condition: bool, detail: object) -> None:
    CHECKS.append({"name": name, "passed": bool(condition), "detail": detail})


def v2(n: int) -> int:
    if n == 0:
        return 10**18
    return (abs(n) & -abs(n)).bit_length() - 1


def h_coefficients(g: int, limit: int) -> list[int]:
    out = [0] * (limit + 1)
    m = 0
    while (2 << m) <= limit or 3 * (1 << m) <= limit:
        if (2 << m) <= limit:
            out[2 << m] += 4 ** (g * m)
        if 3 * (1 << m) <= limit:
            out[3 * (1 << m)] += (2**g) * 4 ** (g * m)
        m += 1
    return out


def remainder(g: int, limit: int, beta: int | None = None) -> list[int]:
    if beta is None:
        beta = -(2**g)
    h = h_coefficients(g, limit)
    out = [h[j] + (beta * h[j - 1] if j else 0) for j in range(limit + 1)]
    out[2] -= 1
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "report",
        nargs="?",
        default=str(Path(__file__).parent / "output" / "report.json"),
    )
    args = parser.parse_args()

    rows = []
    ok = True
    for g in range(1, 9):
        r = remainder(g, 96)
        order = next(j for j, coefficient in enumerate(r) if coefficient)
        nonzero = [(j, coefficient, v2(coefficient)) for j, coefficient in enumerate(r[5:], 5) if coefficient]
        minimum = min(row[2] for row in nonzero)
        equality_degrees = [j for j, _, valuation in nonzero if valuation == 3 * g]
        good = (
            order == 5
            and r[5] == -(2 ** (3 * g))
            and minimum == 3 * g
            and equality_degrees == [5, 6]
        )
        ok &= good
        rows.append(
            {
                "g": g,
                "order": order,
                "leading": r[5],
                "minimum_v2_from_degree_5": minimum,
                "equality_degrees": equality_degrees,
                "coefficients_2_through_12": r[2:13],
                "ok": good,
            }
        )
    check("remainder_order_5_leading_minus_2_pow_3g", ok, rows)

    rows = []
    ok = True
    for n in range(1, 11):
        # B(q_n) has q-exponents {0,2^n}; the largest exponent in U_n is
        # 3*2^(n-1), while A(q_n) has exponent 2*2^n.
        product_exponents = [
            b + u
            for b in (0, 1 << n)
            for j in range(n)
            for u in (2 * (1 << j), 3 * (1 << j))
        ]
        observed = max(product_exponents + [2 * (1 << n)])
        expected = 5 * (1 << (n - 1))
        good = observed == expected
        ok &= good
        rows.append({"n": n, "observed": observed, "expected": expected, "ok": good})
    check("cleared_denominator_exponent_5_times_2_pow_n_minus_1", ok, rows)

    ratio = Fraction(5 * 2, 5)
    cert = 2**10 > 3**5
    check(
        "two_completion_ratio_2_and_exact_certificate",
        ratio == 2 and cert,
        {"ratio": str(ratio), "2^10": 2**10, "3^5": 3**5},
    )

    mutation_rows = []
    mutation_ok = True
    for g in (1, 2, 3, 5):
        mutant = remainder(g, 32, beta=-(2 ** (g + 1)))
        order = next(j for j, coefficient in enumerate(mutant) if coefficient)
        rejected = order < 5
        mutation_ok &= rejected
        mutation_rows.append({"g": g, "mutant_order": order, "rejected": rejected})
    check(
        "mutation_wrong_B_rebuilds_object_and_breaks_order_5",
        mutation_ok,
        {
            "failing_predicate": "B*H_g-A vanishes through degree 4",
            "mutation": "replace the rebuilt coefficient -2^g by -2^(g+1)",
            "rows": mutation_rows,
        },
    )

    failures = [row for row in CHECKS if not row["passed"]]
    report = {
        "claim": "L697_degree_one_mahler_pinch",
        "scope": (
            "Finite exact checks of the displayed remainder, exponent ledger, ratio, "
            "power certificate, and one rebuilt mutation. The quantified proof is ../_proof.md."
        ),
        "arithmetic": "Python arbitrary-precision integers and exact Fraction; no floating point",
        "checks": CHECKS,
        "summary": {"total": len(CHECKS), "failures": len(failures)},
    }
    destination = Path(args.report)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"wrote {destination}: {len(CHECKS)} checks, {len(failures)} failures")
    for row in failures:
        print(f"FAIL: {row['name']}", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
