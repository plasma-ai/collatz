#!/usr/bin/env python3
"""Cheap PR-1(b) breadth probe on the four committed off-line witnesses.

Exact integers, standard library only.  The page's (L,K,G,M) convention has
Delta=L+K and S=2L+K, so M divides 3^Delta-2^S.  For each relation
2^a 3^b == 1 (mod M), the coupling-law composition predicts

    ord_M(2)/gcd(ord_M(2),ord_M(3)) | a,
    ord_M(3)/gcd(ord_M(2),ord_M(3)) | b.
"""

import argparse
import json
from math import gcd, isqrt


ROWS = [
    # L, K, G, M, a, b
    (15, 12, 61, 52910671703, -1084390, -1686875),
    (16, 12, 4235, 1247840947, -344664, -541638),
    (16, 12, 121, 43674433145, 689328, 1083276),
    (16, 12, 55, 96083752919, 1723364, 2708162),
]


def factorint(n: int) -> dict[int, int]:
    assert n >= 1
    out: dict[int, int] = {}
    while n % 2 == 0:
        out[2] = out.get(2, 0) + 1
        n //= 2
    d = 3
    while d <= isqrt(n):
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def phi_from_factorization(fac: dict[int, int]) -> int:
    ans = 1
    for p, e in fac.items():
        ans *= (p - 1) * p ** (e - 1)
    return ans


def order(a: int, m: int, phi: int) -> int:
    assert gcd(a, m) == 1
    o = phi
    for q in factorint(phi):
        while o % q == 0 and pow(a, o // q, m) == 1:
            o //= q
    assert pow(a, o, m) == 1
    return o


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    results = []
    for L, K, G, M, a, b in ROWS:
        Delta, S = L + K, 2 * L + K
        assert (pow(3, Delta, M) - pow(2, S, M)) % M == 0
        fac = factorint(M)
        phi = phi_from_factorization(fac)
        P, R = order(2, M, phi), order(3, M, phi)
        g = gcd(P, R)
        pp, rr = P // g, R // g
        relation = pow(2, a, M) * pow(3, b, M) % M
        row = {
            "L": L,
            "K": K,
            "Delta": Delta,
            "S": S,
            "G": G,
            "M": M,
            "factor_M": {str(p): e for p, e in fac.items()},
            "witness": [a, b],
            "ord2": P,
            "ord3": R,
            "g": g,
            "p_reduced": pp,
            "r_reduced": rr,
            "conductor_law": S % pp == 0 and Delta % rr == 0,
            "relation_residue": relation,
            "witness_divisibilities": a % pp == 0 and b % rr == 0,
        }
        assert row["conductor_law"]
        assert relation == 1
        assert row["witness_divisibilities"]
        results.append(row)
    payload = {
        "probe": "PR-1b relation-lattice composition",
        "rows_checked": len(results),
        "all_pass": True,
        "rows": results,
    }
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("PASS PR-1b: 4/4 committed off-line witnesses satisfy the exact relation and both reduced-order divisibilities")


if __name__ == "__main__":
    main()
