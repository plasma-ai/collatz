#!/usr/bin/env python3
"""Exact driver for the fiber-itinerary identity chain at the four
enumerable decided rows.  For each row it computes, by independent
implementations, (i) the parity-itinerary counts V_1, V_2 (canonical
representatives, inverse-doubling reading via modular powers), (ii) the
forced-bit membership counts (a = -rho * q^{-1} mod 2^{kS} with all
forced separator bits zero), (iii) the W-set intersection counts
|W meet 2^S W| and |W meet 3^Delta W| in Z/q, and the genesis residues
2^S mod q, 3^Delta mod q; at the 46075 row it adds (iv) the direct
primary enumeration over A_2 (all 2^22 corner words, pairwise block
sums).  Writes a JSON certificate; asserts nothing beyond structural
sanity -- the verifier owns the recorded-figure comparison."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

# (pattern, M, r) rows with q = M * 3^r <= 588665 -- the enumerable
# decided rows of the periodic_conductor_order_import family.
ROWS = [
    ("1122222", 7153, 0),
    ("122222", 46075, 0),
    ("11222222", 84095, 0),
    ("12122222", 588665, 0),
]

DIRECT_ROW = 46075  # the row that also runs the direct A_2 enumeration


def geometry(pattern: str, m: int, r: int) -> dict:
    p = tuple(int(c) for c in pattern)
    length, delta = len(p), sum(p)
    s = length + delta
    f1, acc = [], 0
    for d in p:
        acc += 1 + d
        f1.append(acc - 1)
    q = m * 3**r
    return {
        "pattern": pattern, "L": length, "delta": delta, "S": s,
        "M": m, "r": r, "q": q, "F1": f1, "F2": f1 + [f + s for f in f1],
    }


def itinerary_counts(geo: dict) -> tuple[int, int, list[int]]:
    """V_1, V_2 by the parity itinerary, plus the V_2 members."""
    q = geo["q"]
    inv2 = pow(2, -1, q)
    p1 = [pow(inv2, f, q) for f in geo["F1"]]
    p2 = [pow(inv2, f, q) for f in geo["F2"]]
    v1 = v2 = 0
    members2: list[int] = []
    for rho in range(1, q):
        if all((rho * pf) % q % 2 == 0 for pf in p1):
            v1 += 1
        if all((rho * pf) % q % 2 == 0 for pf in p2):
            v2 += 1
            members2.append(rho)
    return v1, v2, members2


def forced_bit_counts(geo: dict) -> tuple[int, int]:
    """V_1, V_2 by forced-bit membership of a = -rho * q^{-1} mod 2^{kS}."""
    q, s = geo["q"], geo["S"]
    n1, n2 = 1 << s, 1 << (2 * s)
    u1inv, u2inv = pow(-q, -1, n1), pow(-q, -1, n2)
    v1 = v2 = 0
    for rho in range(1, q):
        a1 = (u1inv * rho) % n1
        if all(not (a1 >> f) & 1 for f in geo["F1"]):
            v1 += 1
        a2 = (u2inv * rho) % n2
        if all(not (a2 >> f) & 1 for f in geo["F2"]):
            v2 += 1
    return v1, v2


def intersection_data(geo: dict) -> dict:
    q, s, delta = geo["q"], geo["S"], geo["delta"]
    inv2 = pow(2, -1, q)
    p1 = [pow(inv2, f, q) for f in geo["F1"]]
    w = {rho for rho in range(1, q)
         if all((rho * pf) % q % 2 == 0 for pf in p1)}
    g2s, g3d = pow(2, s, q), pow(3, delta, q)
    return {
        "W": len(w),
        "int_2S": len(w & {(g2s * x) % q for x in w}),
        "int_3D": len(w & {(g3d * x) % q for x in w}),
        "genesis_2S": g2s, "genesis_3D": g3d,
        "genesis_equal_mod_M": pow(2, s, geo["M"]) == pow(3, delta, geo["M"]),
    }


def direct_a2_count(geo: dict) -> int:
    """Direct primary enumeration: a in A_2 with u*a mod 2^{2S} in (0,q)."""
    import numpy as np

    s, q = geo["S"], geo["q"]
    n = 1 << (2 * s)
    u = (-q) % n
    free = [b for b in range(s) if b not in set(geo["F1"])]
    a1 = np.zeros(1 << len(free), dtype=np.int64)
    for i, b in enumerate(free):
        idx = np.arange(a1.size)
        a1 |= ((idx >> i) & 1).astype(np.int64) << b
    lo = (u * a1) % n                    # u * a1 mod N
    hi = (u * ((1 << s) * a1 % n)) % n   # u * 2^S * a2 mod N
    count = 0
    for h in hi:
        rho = (lo + h) % n
        count += int(((rho > 0) & (rho < q)).sum())
    return count


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certificate", required=True)
    args = ap.parse_args()
    rows = []
    for pattern, m, r in ROWS:
        geo = geometry(pattern, m, r)
        v1_it, v2_it, members2 = itinerary_counts(geo)
        v1_fb, v2_fb = forced_bit_counts(geo)
        inter = intersection_data(geo)
        row = dict(geo)
        row.update({
            "V1_itinerary": v1_it, "V2_itinerary": v2_it,
            "V1_forced_bit": v1_fb, "V2_forced_bit": v2_fb,
            **inter,
        })
        if geo["q"] == DIRECT_ROW:
            row["V2_direct_A2"] = direct_a2_count(geo)
            row["V2_members"] = members2
        rows.append(row)
    Path(args.certificate).write_text(
        json.dumps({"rows": rows}, indent=2, sort_keys=True))
    print(f"driver: wrote {len(rows)} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
