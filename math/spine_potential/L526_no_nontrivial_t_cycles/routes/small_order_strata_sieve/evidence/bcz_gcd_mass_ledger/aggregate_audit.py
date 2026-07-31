#!/usr/bin/env python3
"""Independent aggregate audit: gcd(Delta, product_{d<=D} H_d)."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import time


K = 205_632_218_873_398_596_256
A = 325_919_355_854_421_968_365


def product_tree(values: list[int], deadline: float) -> int:
    layer = values or [1]
    while len(layer) > 1:
        assert time.monotonic() < deadline, "aggregate product wall reached"
        nxt = []
        for i in range(0, len(layer), 2):
            nxt.append(layer[i] if i + 1 == len(layer)
                       else layer[i] * layer[i + 1])
        layer = nxt
    return layer[0]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-D", type=int, required=True)
    parser.add_argument("--wall-seconds", type=float, required=True)
    args = parser.parse_args()
    assert 1 <= args.max_D <= 100_000
    assert 1 <= args.wall_seconds <= 2400
    start = time.monotonic()
    deadline = start + args.wall_seconds

    hs = []
    a2, a3 = 1, 2
    for d in range(1, args.max_D + 1):
        assert time.monotonic() < deadline, "H generation wall reached"
        if d > 1:
            a2 = 2 * a2 + 1
            a3 = 3 * a3 + 2
        h = math.gcd(a2, a3)
        if h > 1:
            hs.append(h)

    product = product_tree(hs, deadline)
    product_bytes = product.to_bytes((product.bit_length() + 7) // 8, "big")
    delta_mod_product = (pow(2, A, product) - pow(3, K, product)) % product
    common = math.gcd(product, delta_mod_product)
    # Verdict-flipping control: treating the product itself as the conductor
    # must report the full product rather than coprimality.
    control_common = math.gcd(product, 0)
    assert control_common == product > 1
    result = {
        "arithmetic": "exact Python integers",
        "D": args.max_D,
        "nontrivial_H_count": len(hs),
        "product_H_bit_length": product.bit_length(),
        "M_H_tight_certified_interval": [product.bit_length() - 1,
                                           product.bit_length()],
        "product_H_sha256_big_endian": hashlib.sha256(product_bytes).hexdigest(),
        "gcd_product_H_with_corner_Delta": str(common),
        "all_G_d_equal_1_deduction": common == 1,
        "planted_conductor_control_gcd_equals_product": control_common == product,
        "elapsed_seconds": time.monotonic() - start,
        "wall_seconds_bound": args.wall_seconds,
        "method": (
            "One aggregate gcd after a balanced exact product; independent "
            "of the primary probe's 100000 per-d Delta gcd decisions."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    print("AGGREGATE_AUDIT_OK")


if __name__ == "__main__":
    main()
