#!/usr/bin/env python3
"""Out-of-sample coupling-law cell p=37 at (1054,665)."""

import argparse
import json
from math import gcd


def order(a: int, p: int) -> int:
    o = p - 1
    for q in (2, 3):  # 36 = 2^2 * 3^2
        while o % q == 0 and pow(a, o // q, p) == 1:
            o //= q
    return o


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    A, K, p = 1054, 665, 37
    assert (pow(2, A, p) - pow(3, K, p)) % p == 0
    P, R = order(2, p), order(3, p)
    g = gcd(P, R)
    assert (P, R, P // g, R // g) == (36, 18, 2, 1)
    assert A % (P // g) == 0 and K % (R // g) == 0
    payload = {
        "probe": "out-of-sample p=37 at (1054,665)",
        "A": A, "K": K, "p": p, "ord2": P, "ord3": R,
        "g": g, "p_reduced": P // g, "r_reduced": R // g,
        "all_pass": True,
    }
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("PASS out-of-sample p=37: ord2=36, ord3=18, reduced pair (2,1) divides (1054,665)")


if __name__ == "__main__":
    main()
