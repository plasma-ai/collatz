#!/usr/bin/env python3
"""Independent 100-block product certificate for R-21.

For C=(|2^1054-3^665|)/37, each block computes
gcd(C, product_{d in block}(2^d-1)).  Unit gcd in all 100 blocks through
d=10^7 proves that no prime divisor of C has 2-order at most 10^7.
"""

import argparse
import json
from math import gcd


def exact_order_37() -> int:
    o = 36
    for q in (2, 3):
        while o % q == 0 and pow(2, o // q, 37) == 1:
            o //= q
    assert o == 36 and pow(2, o, 37) == 1
    return o


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=10_000_000)
    ap.add_argument("--blocks", type=int, default=100)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    assert args.limit == 10_000_000 and args.blocks == 100
    assert args.limit % args.blocks == 0

    D = abs(2**1054 - 3**665)
    exposed = gcd(D, 2**36 - 1)
    assert exposed == 37
    assert D % 37 == 0 and D % (37**2) != 0
    C = D // 37
    assert gcd(C, 6) == 1 and C > 1
    assert exact_order_37() == 36

    block_size = args.limit // args.blocks
    residue = 1
    product = 1
    rows = []
    for d in range(1, args.limit + 1):
        residue = (2 * residue) % C
        product = (product * (residue - 1)) % C
        if d % block_size == 0:
            g = gcd(product, C)
            assert g == 1, (d, g)
            rows.append({
                "block": len(rows) + 1,
                "d_start": d - block_size + 1,
                "d_end": d,
                "product_mod_C": str(product),
                "gcd_with_C": g,
            })
            product = 1
    assert len(rows) == args.blocks
    payload = {
        "probe": "R-21 independent 100-block product verifier",
        "A": 1054,
        "K": 665,
        "D": str(D),
        "D_bits": D.bit_length(),
        "exposed_gcd_with_2pow36_minus_1": exposed,
        "ord_37_2": 36,
        "residual_C": str(C),
        "residual_bits": C.bit_length(),
        "limit": args.limit,
        "blocks": args.blocks,
        "block_size": block_size,
        "all_block_gcds_one": True,
        "conclusion": "every prime divisor of C has ord_p(2)>10000000; hence ord_D(2)>10000000",
        "block_rows": rows,
    }
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("PASS R-21: 100/100 product blocks coprime to the 1035-bit residual; ord_D(2) > 10^7")


if __name__ == "__main__":
    main()
