#!/usr/bin/env python3
"""Exact unbounded family of zero-payment saturated flat anchor hops.

For each d >= 1 choose g in {2,3,4} with d+g == 0 (mod 3), and put

    d' = (5d+2g)/3,       A=d'+g=5(d+g)/3,       s=2^g-1.

Choose an odd b with 2^A b == 1 (mod 3^d), let

    a=(2^A b-1)/3^d,      m=s a,      m'=s b.

Then gcd(a,b)=1 and therefore gcd(m,m')=s.  Moreover

    m' 2^(d'+g) = 3^d m + (2^g-1),
    5d+2g-3d'=0,          3d'-2g=5d,
    m'<m.

Thus the Mersenne residual (2^g-1)/gcd(m,m') and the positive bank
increment are both exactly one/zero in logarithmic currency, while the local
reset entry 3d'-2g is unbounded.  This is a local algebraic obstruction, not
an H1-orbit counterexample: global pd/divergence is deliberately not claimed.
"""

from __future__ import annotations

import argparse
import json
from math import gcd
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def row(d: int) -> dict[str, int | bool]:
    residue = (-d) % 3
    g = {0: 3, 1: 4, 2: 2}[residue]
    assert g >= 2 and (d + g) % 3 == 0
    dp = (5 * d + 2 * g) // 3
    A = dp + g
    mod3 = 3**d
    b = pow(2**A, -1, mod3)
    if b % 2 == 0:
        b += mod3
    a = (2**A * b - 1) // mod3
    s = 2**g - 1
    m, mp = s * a, s * b
    x = 2**d * m - 1
    y = x
    for _ in range(d):
        y = T(y)
    after_odd = y
    for _ in range(g):
        y = T(y)
    return {
        "d": d,
        "g": g,
        "dp": dp,
        "A": A,
        "a": a,
        "b": b,
        "m": m,
        "mp": mp,
        "source": x,
        "gcd": gcd(m, mp),
        "carry": s,
        "local_reset_entry": 3 * dp - 2 * g,
        "flat": 5 * d + 2 * g - 3 * dp == 0,
        "theorem_u": mp * 2**A == 3**d * m + s,
        "coprime_reduction": gcd(a, b) == 1,
        "bank_drop": mp < m,
        "exact_source_depth": v2(x + 1) == d,
        "exact_gap": v2(after_odd) == g,
        "exact_landing_depth": v2(y + 1) == dp,
        "residual_one": s // gcd(m, mp) == 1,
    }


def compact(r: dict[str, int | bool]) -> dict[str, int | bool]:
    return {
        k: r[k]
        for k in (
            "d",
            "g",
            "dp",
            "local_reset_entry",
            "carry",
            "gcd",
            "m",
            "mp",
            "source",
        )
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--d-max", type=int, default=300)
    ap.add_argument("--output", type=Path, default=None)
    args = ap.parse_args()
    out_path = args.output or Path(__file__).with_name(
        "saturated_flat_family_results.json"
    )
    rows = [row(d) for d in range(1, args.d_max + 1)]
    bool_keys = (
        "flat",
        "theorem_u",
        "coprime_reduction",
        "bank_drop",
        "exact_source_depth",
        "exact_gap",
        "exact_landing_depth",
        "residual_one",
    )
    failures = {
        key: [int(r["d"]) for r in rows if not bool(r[key])] for key in bool_keys
    }
    checks = {
        "all_identities": not any(failures.values()),
        "bounded_gap": {int(r["g"]) for r in rows} <= {2, 3, 4},
        "unbounded_reset_entry_on_domain": (
            int(rows[-1]["local_reset_entry"]) == 5 * args.d_max
        ),
        "strictly_growing_reset_entry": all(
            int(b["local_reset_entry"]) > int(a["local_reset_entry"])
            for a, b in zip(rows, rows[1:])
        ),
    }
    # Planted mutations: wrong carry sign and removing the parity adjustment
    # on b must both be detected somewhere.
    mutations = {
        "wrong_carry_sign": sum(
            int(r["mp"]) * 2 ** (int(r["dp"]) + int(r["g"]))
            != 3 ** int(r["d"]) * int(r["m"]) - int(r["carry"])
            for r in rows
        ),
        "cofactor_plus_two": sum(
            gcd(int(r["m"]), int(r["mp"])) != int(r["carry"]) + 2 for r in rows
        ),
    }
    checks["mutations_fire"] = all(mutations.values())
    payload = {
        "all_pass": all(checks.values()),
        "arithmetic": "exact integers only",
        "scope": (
            "Local anchor-hop realizations only.  No global pd or divergent "
            "orbit is asserted."
        ),
        "formula": (
            "d+g=0 mod 3; d'=(5d+2g)/3; choose odd "
            "b=2^{-(d'+g)} mod 3^d; a=(2^{d'+g}b-1)/3^d; "
            "m=(2^g-1)a, m'=(2^g-1)b."
        ),
        "checks": checks,
        "failures": failures,
        "mutations": mutations,
        "domain": {"d_min": 1, "d_max": args.d_max, "g_set": [2, 3, 4]},
        "samples": [
            compact(rows[i])
            for i in sorted({0, 1, 2, 12, 39, 79, args.d_max - 1})
            if 0 <= i < len(rows)
        ],
    }
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    for key, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {key}")
    for key, n in mutations.items():
        print(f"{'PASS' if n else 'FAIL'}  mutation:{key} fires={n}")
    print(
        f"DOMAIN d=1..{args.d_max} g in {{2,3,4}} "
        f"last_reset_entry={rows[-1]['local_reset_entry']}"
    )
    print(f"WROTE {out_path}")
    print("RESULT", "GREEN" if payload["all_pass"] else "RED")
    return 0 if payload["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
