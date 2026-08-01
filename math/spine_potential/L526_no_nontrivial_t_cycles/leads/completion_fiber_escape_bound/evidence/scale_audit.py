#!/usr/bin/env python3
"""Integer-only scale audit for the corrected escape estimate.

This audits what the estimate can *certify*, not whether the desired fiber
bound is false.  For L_b=2^b-1 and b>=18, the escape block length B_L is
strictly greater than 2b.  Thus the guaranteed Fourier exponent
floor(s/B_L)/32 is < s/(64b).  Relative O(1) fiber multiplicity by the
triangle bound needs that exponent at least log(L_b-1)>(b-1)/2.  Whenever
s <= 32b(b-1), the escape guarantee is therefore insufficient.
"""

import argparse
import json
from pathlib import Path


def first_b(s: int) -> int:
    lo, hi = 18, 18
    while 32 * hi * (hi - 1) < s:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if 32 * mid * (mid - 1) >= s:
            hi = mid
        else:
            lo = mid + 1
    return lo


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cube-dimension", type=int, required=True)
    ap.add_argument("--bits-per-crossing", type=int, required=True)
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    s = args.cube_dimension
    b = first_b(s)
    # At t=2b the block escape inequality has not yet fired because
    # 8*4^(2b) < (2^b-1)*3^(2b).  It suffices to check the stronger
    # 8*(8/9)^b < 1, and monotonicity reduces all b>=18 to b=18.
    base_escape = 8 * pow(8, 18) < pow(9, 18)
    assert base_escape
    assert 32 * b * (b - 1) >= s
    assert b == 18 or 32 * (b - 1) * (b - 2) < s
    r_floor = (b + args.bits_per_crossing - 1) // args.bits_per_crossing
    out = {
        "cube_dimension": s,
        "first_uncovered_modulus_bits": b,
        "bits_per_crossing_surrogate": args.bits_per_crossing,
        "first_uncovered_crossing_surrogate": r_floor,
        "exact_conditions": {
            "8_times_8pow18_lt_9pow18": base_escape,
            "32_b_bminus1_ge_s": True,
            "predecessor_fails": b == 18 or 32 * (b - 1) * (b - 2) < s,
        },
    }
    args.json_out.write_text(json.dumps(out, indent=2) + "\n")
    print("[06-B] scale audit of the corrected escape guarantee")
    print(f"cube dimension s={s}")
    print(f"first modulus bit length b with 32*b*(b-1)>=s: {b}")
    print(f"at {args.bits_per_crossing} bits/crossing, surrogate crossing index: {r_floor}")
    print("RESULT: PASS (the guarantee has an uncovered large-modulus regime; no falsity of the fiber theorem asserted)")


if __name__ == "__main__":
    main()
