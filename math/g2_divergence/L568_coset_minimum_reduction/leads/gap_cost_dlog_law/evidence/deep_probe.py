#!/usr/bin/env python3
"""Adversarial horizon extension for P5's preregistered zero-run fit."""

from __future__ import annotations

import argparse
import json


def internal_runs(n: int, bits: int):
    positions = [i for i in range(bits) if (n >> i) & 1]
    return [
        (b - a - 1, a + 1, b - 1)
        for a, b in zip(positions, positions[1:])
        if b > a + 1
    ]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-d", type=int, default=1_000_000)
    ap.add_argument("--bits", type=int, default=256)
    ap.add_argument("--original-bits", type=int, default=64)
    args = ap.parse_args()
    if not (1 <= args.max_d <= 10_000_000):
        raise SystemExit("--max-d must lie in [1,10000000]")
    if not (65 <= args.bits <= 512):
        raise SystemExit("--bits must lie in [65,512]")
    if not (8 <= args.original_bits < args.bits):
        raise SystemExit("--original-bits must lie in [8,bits)")

    modulus = 1 << args.bits
    mask = modulus - 1
    inv3 = pow(3, -1, modulus)
    residue = 1
    first_failure = None
    failures = 0
    max_run = (0, None, None, None)
    first_failure_visible_at_original_horizon = None
    failure_rows = []
    for d in range(1, args.max_d + 1):
        residue = (residue * inv3) & mask
        runs = internal_runs(residue, args.bits)
        # On ties retain the earliest occurrence; this makes the witness's
        # first conductor intrinsic rather than an artifact of the horizon.
        run, lo, hi = max(runs, key=lambda row: row[0], default=(0, 0, -1))
        if run > max_run[0]:
            max_run = (run, d, lo, hi)
        L = d.bit_length()  # ceil(log2(d+1))
        if run > 2 * L:
            failures += 1
            row = {
                "d": d,
                "run": run,
                "L": L,
                "zero_bits": [lo, hi],
                "bracketing_one_bits": [lo - 1, hi + 1],
            }
            if len(failure_rows) < 20:
                failure_rows.append(row)
            if first_failure is None:
                first_failure = row
            if hi < args.original_bits:
                first_failure_visible_at_original_horizon = (
                    first_failure_visible_at_original_horizon or row
                )

    if first_failure is None:
        raise AssertionError("extended horizon unexpectedly found no failure")
    # The first witness is expected to explain exactly why 64 bits missed it.
    d = first_failure["d"]
    lo, hi = first_failure["zero_bits"]
    g = hi + 1
    residue_g = pow(pow(3, d), -1, 1 << g)
    m = residue_g
    assert m.bit_length() - 1 == lo - 1
    assert pow(3, d) * m % (1 << g) == 1
    assert g - (m.bit_length() - 1) - 1 == first_failure["run"]

    print(
        json.dumps(
            {
                "bounds": {
                    "d": [1, args.max_d],
                    "expanded_bits": args.bits,
                    "original_bits": args.original_bits,
                    "runs": "internal zero runs bracketed by one bits",
                },
                "benchmark": "run <= 2*ceil(log2(d+1))",
                "failures": failures,
                "first_failures": failure_rows,
                "global_max": {
                    "run": max_run[0],
                    "d": max_run[1],
                    "zero_bits": [max_run[2], max_run[3]],
                },
                "first_failure_certificate": {
                    **first_failure,
                    "conductor_g": g,
                    "least_positive_representative_m": str(m),
                    "m_bits": m.bit_length(),
                    "congruence": f"3^{d}*m == 1 (mod 2^{g})",
                    "visible_below_original_bit_horizon": hi
                    < args.original_bits,
                },
                "original_horizon_would_find_failure": (
                    first_failure_visible_at_original_horizon is not None
                ),
                "scope": (
                    "falsifies the fitted constant 2, not the elementary "
                    "dlog law or a general polylogarithmic theorem"
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
