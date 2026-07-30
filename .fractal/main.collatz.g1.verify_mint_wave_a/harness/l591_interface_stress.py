#!/usr/bin/env python3
"""Backward 2-adic interface stress for L591 (I.3).

The exponent for the high-valuation cases is generated from the target
congruence, one 2-adic bit at a time; no forward exponent scan is used.
"""

from __future__ import annotations

import argparse


BOUNDARY_N = (50, 100, 500)
BOUNDARY_K = (1, 3, 5)


def lift_exponent(m: int, target_bits: int) -> int:
    """Find O with 3^O*m == 1 mod 2^target_bits, starting at modulus 8."""
    if target_bits < 3 or m % 8 != 3:
        raise ValueError("lift requires target_bits >= 3 and m == 3 mod 8")
    exponent = 1
    if (pow(3, exponent, 8) * (m % 8) - 1) % 8 != 0:
        raise AssertionError("base lift failed")
    for bits in range(3, target_bits):
        modulus = 1 << (bits + 1)
        step = 1 << (bits - 2)
        candidates = (exponent, exponent + step)
        hits = [
            cand
            for cand in candidates
            if (pow(3, cand, modulus) * (m % modulus) - 1) % modulus == 0
        ]
        if len(hits) != 1:
            raise RuntimeError(f"non-unique lift at modulus 2^{bits + 1}")
        exponent = hits[0]
    return exponent


def certified_v2_product_minus_one(m: int, exponent: int, cap: int = 4096) -> int:
    """Compute v2(3^exponent*m-1) modulo 2^cap; raise if cap is reached."""
    modulus = 1 << cap
    residue = (pow(3, exponent, modulus) * (m % modulus) - 1) % modulus
    if residue == 0:
        raise RuntimeError("valuation cap exhausted")
    return (residue & -residue).bit_length() - 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--mutate", choices=("none", "fake_cap10"), default="none"
    )
    args = parser.parse_args()

    # From (I.3): max{...} >= 10, log(3)>1, log H >= log(2)>2/3,
    # and 0<log(2)<1. Hence the RHS is strictly greater than
    # 48*100*1*(2/3)=3200, without any floating-point evaluation.
    certified_rhs_floor = 10 if args.mutate == "fake_cap10" else 3200
    checks: list[tuple[str, bool]] = []
    first_failure = None

    for n in BOUNDARY_N:
        for k in BOUNDARY_K:
            m = (1 << n) - k
            if k == 5:
                exponent = lift_exponent(m, target_bits=24)
            else:
                # The two non-liftable residue classes are still exercised.
                exponent = 1 if k == 1 else 2
            valuation = certified_v2_product_minus_one(m, exponent)
            good = valuation <= certified_rhs_floor
            name = f"I3_boundary_N{n}_k{k}_O{exponent}_v2_{valuation}"
            checks.append((name, good))
            print(
                f"{'PASS' if good else 'FAIL'}  N={n} k={k} "
                f"O={exponent} v2={valuation} rhs_floor={certified_rhs_floor}"
            )
            if not good and first_failure is None:
                first_failure = (n, k, m, exponent, valuation)

    if first_failure is not None:
        n, k, m, exponent, valuation = first_failure
        print(
            "first_failing_input="
            f"N={n}, k={k}, m={m}, O={exponent}, v2={valuation}"
        )
    all_pass = all(good for _, good in checks)
    print(f"all_pass={all_pass}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
