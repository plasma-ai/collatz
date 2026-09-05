#!/usr/bin/env python3
"""Independent implementation of the two-block reduction.

Unlike two_block_kill.py, this derives S by affine concatenation and checks
the cofactor divisibility through modular equivalence.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def affine_concat(word: list[int]) -> tuple[int, int, int]:
    """Return (odd_count, length, rho) by the recurrence rho <- 3^v rho+2^i v."""
    odd = 0
    rho = 0
    for i, bit in enumerate(word):
        rho = (3 if bit else 1) * rho + (2**i if bit else 0)
        odd += bit
    return odd, len(word), rho


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output_dir",
        nargs="?",
        default=str(Path(__file__).with_name("output") / "independent"),
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    failures: list[str] = []
    rows = 0
    modular_rows = 0

    for K in range(2, 15):
        for L in range(2, 15):
            delta = 2 ** (K + L) - 3**K
            if delta == 0:
                failures.append("unexpected zero delta")
                continue
            for a in range(1, K):
                b = K - a
                for e in range(1, L):
                    f = L - e
                    word = [1] * a + [0] * e + [1] * b + [0] * f
                    odd, length, s = affine_concat(word)
                    r = 2 ** (a + f) * (2**e - 1) + 3**a * (2**f - 1)
                    rows += 1
                    if (odd, length) != (K, K + L):
                        failures.append("affine word totals mismatch")
                    if 3**b * r - 2**f * s != delta:
                        failures.append("independent complement identity mismatch")
                    if delta % 3:
                        modular_rows += 1
                        if (s % delta == 0) != (r % delta == 0):
                            failures.append("modular equivalence mismatch")

    # Re-derive the corner comparison with deliberately different, sharper
    # term exponents.
    K = 205632218873398596256
    A = 325919355854421968365
    L = A - K
    B = 74
    max_term1 = max(a + L for a in range(1, B))
    max_term2 = max(2 * a + (L - e) for a in range(1, B) for e in range(1, a + 1))
    envelope = max(max_term1, max_term2) + 1  # sum of two sub-powers
    delta_floor = K - B
    if envelope > L + 147 or delta_floor < envelope:
        failures.append("independent corner exponent comparison failed")

    result = {
        "result": "PASS" if not failures else "FAIL",
        "rows": rows,
        "modular_rows": modular_rows,
        "corner": {
            "max_term1_exponent": max_term1,
            "max_term2_exponent": max_term2,
            "sum_envelope_exponent": envelope,
            "Delta_lower_exponent": delta_floor,
            "margin": delta_floor - envelope,
        },
        "failures": failures,
    }
    (out / "independent_result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(
        f"independent rows={rows} modular_rows={modular_rows}; "
        f"R exponent < {envelope}, Delta exponent > {delta_floor}"
    )
    if failures:
        for failure in failures[:10]:
            print("FAIL:", failure)
    print("INDEPENDENT RESULT", result["result"])
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())

