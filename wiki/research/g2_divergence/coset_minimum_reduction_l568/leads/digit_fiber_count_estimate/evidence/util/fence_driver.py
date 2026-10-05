#!/usr/bin/env python3
"""Driver for the folding fence.  Computes (i) the two artificial-modulus
fold exhibits -- pi = 122222 at q = 2^17 - 1 and pi = 12122222 at
q = 2^22 - 1 -- by exact vectorized parity-itinerary scans of every
nonzero residue, with the global order and the factor-local condition
counts at the second exhibit; (ii) the exhaustive census of primitive
supercritical {1,2}-patterns of length <= 8 with M_pi > 1, testing both
full-fold conditions (M | gcd(2^S - 1, 3^Delta - 1); ord_M(2) | S);
(iii) the fold audit at all fourteen decided rows: ord_q(2) with a
minimality certificate and |F_2 mod ord_q(2)| = 2L.  Writes a JSON
certificate; the verifier owns the recorded-figure comparison."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

ROWS = [
    ("1122222", 7153, 0),
    ("122222", 46075, 0),
    ("11222222", 84095, 0),
    ("12122222", 588665, 0),
    ("11122222222122", 57646027, 0),
    ("11122222222", 88519643, 0),
    ("11122122222222", 328331719, 0),
    ("122212222222", 2840238085, 0),
    ("112222222222", 14201190425, 0),
    ("112222222222212", 52910671703, 0),
    ("111122222222222", 342842572777, 0),
    ("111222222222222", 3227550973883, 0),
    ("12122212222221222122", 100739194820401, 0),
    ("12122212222221222122", 100739194820401, 1),
]

EXHIBITS = [("122222", (1 << 17) - 1), ("12122222", (1 << 22) - 1)]


def forced_positions(pattern: str) -> tuple[list[int], int, int, int]:
    p = tuple(int(c) for c in pattern)
    length, delta = len(p), sum(p)
    s = length + delta
    f1, acc = [], 0
    for d in p:
        acc += 1 + d
        f1.append(acc - 1)
    return f1, length, delta, s


def affine_numerator(p: tuple[int, ...]) -> int:
    c = s = 0
    for d in p:
        s += 1 + d
        c = 3**d * c + 2**s
    return c


def factorize(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mult_order(base: int, q: int) -> int:
    """ord_q(base) via the factored Carmichael exponent."""
    fac_q = factorize(q)
    lam = 1
    for p, e in fac_q.items():
        lam = lam * (p - 1) * p ** (e - 1) // math.gcd(
            lam, (p - 1) * p ** (e - 1))
    order = lam
    for p in factorize(lam):
        while order % p == 0 and pow(base, order // p, q) == 1:
            order //= p
    return order


def itinerary_counts_vec(q: int, f1: list[int], s: int) -> tuple[int, int]:
    """V_1, V_2 by vectorized parity itinerary over all rho in (0,q)."""
    inv2 = pow(2, -1, q)
    rho = np.arange(1, q, dtype=np.int64)
    ok1 = np.ones(rho.size, dtype=bool)
    ok2 = np.ones(rho.size, dtype=bool)
    for f in f1:
        even = (rho * pow(inv2, f, q)) % q % 2 == 0
        ok1 &= even
        ok2 &= even
    for f in f1:
        even = (rho * pow(inv2, f + s, q)) % q % 2 == 0
        ok2 &= even
    return int(ok1.sum()), int(ok2.sum())


def census_l_le_8() -> dict:
    """All primitive supercritical {1,2}-patterns, L <= 8, M > 1."""
    found = []
    hits = []
    for length in range(1, 9):
        for mask in range(2**length):
            p = tuple(2 if (mask >> i) & 1 else 1 for i in range(length))
            # primitive: not a repetition of a shorter word
            if any(length % d == 0 and p == p[:d] * (length // d)
                   for d in range(1, length)):
                continue
            delta = sum(p)
            s = length + delta
            f_val = 3**delta - 2**s
            if f_val <= 0:      # supercritical requires 3^Delta > 2^S
                continue
            g = math.gcd(affine_numerator(p), f_val)
            m = f_val // g
            if m <= 1:
                continue
            found.append("".join(map(str, p)))
            cond_gcd = math.gcd(2**s - 1, 3**delta - 1) % m == 0
            cond_ord = s % mult_order(2, m) == 0
            if cond_gcd or cond_ord:
                hits.append("".join(map(str, p)))
    return {"patterns": len(found), "full_fold_hits": hits}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certificate", required=True)
    args = ap.parse_args()

    exhibits = []
    for pattern, q in EXHIBITS:
        f1, length, delta, s = forced_positions(pattern)
        v1, v2 = itinerary_counts_vec(q, f1, s)
        ord_q = mult_order(2, q)
        f2 = f1 + [f + s for f in f1]
        locals_ = []
        for p in sorted(factorize(q)):
            ord_p = mult_order(2, p)
            locals_.append({"prime": p, "ord": ord_p,
                            "local_conditions": len({f % ord_p for f in f2})})
        exhibits.append({
            "pattern": pattern, "q": q, "L": length, "delta": delta, "S": s,
            "V1": v1, "V2": v2, "two_pow_delta_minus_1": 2**delta - 1,
            "ord_q_2": ord_q, "ord_divides_S": s % ord_q == 0,
            "factor_local": locals_,
        })

    audit = []
    for pattern, m, r in ROWS:
        f1, length, delta, s = forced_positions(pattern)
        q = m * 3**r
        ord_q = mult_order(2, q)
        f2 = f1 + [f + s for f in f1]
        prime_divs = sorted(factorize(ord_q))
        audit.append({
            "pattern": pattern, "M": m, "r": r, "q": q, "L": length,
            "ord_q_2": ord_q,
            "order_pow_check": pow(2, ord_q, q) == 1,
            "order_minimal": all(pow(2, ord_q // p, q) != 1
                                 for p in prime_divs),
            "distinct_residues": len({f % ord_q for f in f2}),
            "no_fold": len({f % ord_q for f in f2}) == 2 * length,
        })

    cert = {"exhibits": exhibits, "census": census_l_le_8(), "audit": audit}
    Path(args.certificate).write_text(json.dumps(cert, indent=2, sort_keys=True))
    print("driver: certificate written")
    for e in exhibits:
        print(f"  exhibit q={e['q']}: V1={e['V1']} V2={e['V2']} "
              f"(2^Delta-1={e['two_pow_delta_minus_1']}) ord={e['ord_q_2']}")
    print(f"  census: {cert['census']['patterns']} patterns, "
          f"hits={cert['census']['full_fold_hits']}")
    print(f"  audit: {sum(a['no_fold'] for a in audit)}/{len(audit)} no-fold")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
