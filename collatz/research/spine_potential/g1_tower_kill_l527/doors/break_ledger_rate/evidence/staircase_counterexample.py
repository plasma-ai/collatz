#!/usr/bin/env python3
"""Exact witnesses against the proposed iterated-ceiling cheap-window bounds.

For alpha = log_2(3), F(d) = ceil(alpha*d), and delta = p/q, the test

    {alpha*d} > 1-delta

is decided without floating point.  If k=floor(alpha*d), it is equivalent to

    3^(q*d) > 2^(q*(k+1)-p).

The three hard-coded starts were found by a non-certifying floating-point
scan, but every reported step and every verdict below is rechecked by the
exact integer comparison above.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


WITNESSES = [
    # (delta numerator, delta denominator, proposed upper bound, start)
    (1, 2, 12, 15_252),
    (1, 4, 6, 12_835),
    (1, 10, 3, 12_999),
]
STAMP = "3.5"


def digest_positive_integer(n: int) -> dict[str, Any]:
    if n <= 0:
        raise ValueError(n)
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return {
        "bits": n.bit_length(),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "hex_prefix": raw[:12].hex(),
        "hex_suffix": raw[-12:].hex(),
    }


def floor_and_ceil_alpha_d(d: int) -> tuple[int, int]:
    power = 3**d
    floor = power.bit_length() - 1
    # 3^d is odd and exceeds 1, hence is never a power of two.
    return floor, floor + 1


def cheap_certificate(d: int, p: int, q: int) -> dict[str, Any]:
    floor, nxt = floor_and_ceil_alpha_d(d)
    rhs_exp = q * (floor + 1) - p
    lhs = 3 ** (q * d)
    rhs = 1 << rhs_exp
    diff = lhs - rhs
    return {
        "d": d,
        "floor_alpha_d": floor,
        "next_d": nxt,
        "rhs_power_of_two_exponent": rhs_exp,
        "strict": diff > 0,
        "positive_difference_certificate": digest_positive_integer(diff)
        if diff > 0
        else None,
    }


def check_witness(p: int, q: int, proposed: int, start: int) -> dict[str, Any]:
    d = start
    steps = []
    while True:
        cert = cheap_certificate(d, p, q)
        if not cert["strict"]:
            break
        steps.append(cert)
        d = int(cert["next_d"])
        if len(steps) > 100:
            raise AssertionError("unexpectedly long hard-coded witness")
    recurrence_ok = all(
        int(a["next_d"]) == int(b["d"]) for a, b in zip(steps, steps[1:])
    )
    mutation_reversed_threshold_fires = any(
        not (3 ** (q * int(s["d"])) < (1 << int(s["rhs_power_of_two_exponent"])))
        for s in steps
    )
    return {
        "delta": {"numerator": p, "denominator": q},
        "proposed_upper_bound": proposed,
        "start": start,
        "exact_run_length": len(steps),
        "first_failing_d": d,
        "refutes_proposed_bound": len(steps) > proposed,
        "recurrence_exact": recurrence_ok,
        "mutation_reversed_threshold_fires": mutation_reversed_threshold_fires,
        "steps": steps,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("staircase_counterexamples.json"),
    )
    args = ap.parse_args()
    rows = [check_witness(*w) for w in WITNESSES]
    ok = all(
        row["refutes_proposed_bound"]
        and row["recurrence_exact"]
        and row["mutation_reversed_threshold_fires"]
        for row in rows
    )
    result = {
        "stamp": STAMP,
        "status": "PASS" if ok else "FAIL",
        "arithmetic": "exact Python integers; no floating-point verdict",
        "witnesses": rows,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"stamp={STAMP}")
    print(f"RESULT {result['status']}")
    for row in rows:
        delta = row["delta"]
        print(
            f"delta={delta['numerator']}/{delta['denominator']} "
            f"start={row['start']} run={row['exact_run_length']} "
            f"claimed_bound={row['proposed_upper_bound']}"
        )
    print(f"output={args.output}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
