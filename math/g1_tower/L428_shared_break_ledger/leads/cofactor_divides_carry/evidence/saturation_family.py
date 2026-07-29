#!/usr/bin/env python3
"""Exact bounded audit of a carry-saturating one-hop family.

For every integer t >= 0 set

    a = 5 + 32t,       b = 1 + 6t,
    d = 1,             d' = 2,             g = 2,
    m = 3a,            m' = 3b.

Then the corresponding consecutive-anchor hop has

    m' 2^(d'+g) = 3^d m + (2^g-1)

and gcd(m,m') = 3 = 2^g-1.  Thus the local compounded-carry
divisibility is attained exactly at unbounded anchor height.  A separate
bounded orbit computation counts members for which the two displayed anchors
are also consecutive pd anchors with positive clearance.  That count is
finite computational evidence only; the algebraic local family is exact.
"""

from __future__ import annotations

import argparse
import json
from math import gcd
from pathlib import Path


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def anchor_stream(seed: int, hop_cap: int) -> tuple[list[dict[str, int]], bool]:
    x = seed
    if x <= 0 or x % 2 == 0:
        raise ValueError("seed must be positive and odd")
    anchors: list[dict[str, int]] = []
    clock = 0
    for _ in range(hop_cap + 1):
        d = v2(x + 1)
        m = (x + 1) >> d
        anchors.append({"x": x, "d": d, "m": m, "clock": clock})
        if x == 1:
            return anchors, False
        exit_value = 3**d * m - 1
        g = v2(exit_value)
        anchors[-1]["g"] = g
        clock += d + g
        x = exit_value >> g
    return anchors, True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--t-max", type=int, required=True)
    ap.add_argument("--pd-t-max", type=int, required=True)
    ap.add_argument("--hop-cap", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    if min(args.t_max, args.pd_t_max, args.hop_cap) < 0:
        raise SystemExit("bounds must be nonnegative")
    if args.pd_t_max > args.t_max:
        raise SystemExit("--pd-t-max must not exceed --t-max")

    checks = {
        "parameter_parities": True,
        "displayed_anchor_depths": True,
        "displayed_next_anchor": True,
        "hop_identity": True,
        "carry_equals_three": True,
        "endpoint_gcd_equals_carry": True,
        "coprimality_derivation": True,
        "height_strictly_increases": True,
        "all_pd_scan_orbits_closed": True,
        "pd_pair_has_positive_clearance_two": True,
    }
    controls = {
        "deleting_carry_breaks_every_hop": True,
        "changing_g_to_one_breaks_family": False,
    }
    pd_pair_ts: list[int] = []
    capped_ts: list[int] = []
    previous_x = -1

    for t in range(args.t_max + 1):
        a = 5 + 32 * t
        b = 1 + 6 * t
        d, dp, g = 1, 2, 2
        m, mp = 3 * a, 3 * b
        x = (1 << d) * m - 1
        exit_value = 3**d * m - 1
        xp = exit_value >> g
        carry = (1 << g) - 1

        checks["parameter_parities"] &= a % 2 == b % 2 == 1
        checks["displayed_anchor_depths"] &= v2(x + 1) == d and v2(xp + 1) == dp
        checks["displayed_next_anchor"] &= (
            v2(exit_value) == g and xp == 11 + 72 * t
        )
        checks["hop_identity"] &= mp * 2 ** (dp + g) == 3**d * m + carry
        checks["carry_equals_three"] &= carry == 3
        checks["endpoint_gcd_equals_carry"] &= gcd(m, mp) == carry

        # a - 5b = 2t, gcd(b,t)=gcd(1+6t,t)=1, and b is odd.
        checks["coprimality_derivation"] &= (
            a - 5 * b == 2 * t
            and gcd(b, t) == 1
            and b % 2 == 1
            and gcd(a, b) == 1
        )
        checks["height_strictly_increases"] &= x > previous_x
        previous_x = x
        controls["deleting_carry_breaks_every_hop"] &= (
            mp * 2 ** (dp + g) != 3**d * m
        )
        controls["changing_g_to_one_breaks_family"] |= (
            mp * 2 ** (dp + 1) != 3**d * m + 1
        )

        if t > args.pd_t_max:
            continue
        anchors, capped = anchor_stream(x, args.hop_cap)
        if capped:
            capped_ts.append(t)
            checks["all_pd_scan_orbits_closed"] = False
            continue
        if len(anchors) < 2:
            checks["all_pd_scan_orbits_closed"] = False
            continue
        # Verify the formula selected the actual first two anchors before
        # asking the global suffix-record (pd) question.
        if not (
            anchors[0]["x"] == x
            and anchors[0]["d"] == d
            and anchors[0]["m"] == m
            and anchors[0]["g"] == g
            and anchors[1]["x"] == xp
            and anchors[1]["d"] == dp
            and anchors[1]["m"] == mp
        ):
            checks["displayed_next_anchor"] = False
            continue

        scores = [3 * row["d"] - 2 * row["clock"] for row in anchors]
        suffix = scores[:]
        for k in range(len(suffix) - 2, -1, -1):
            suffix[k] = max(suffix[k], suffix[k + 1])
        pd0 = scores[0] == suffix[0]
        pd1 = scores[1] == suffix[1]
        if pd0 and pd1:
            # At the first exit e=d=1, the next-anchor contribution is
            # 3d' - 2g = 2.  Since anchor 1 is pd, no later contribution
            # is larger.
            relative = [
                3 * row["d"] - 2 * (row["clock"] - d)
                for row in anchors[1:]
            ]
            q = max([0] + relative)
            checks["pd_pair_has_positive_clearance_two"] &= q == 2
            pd_pair_ts.append(t)

    checks["pd_scan_nonempty"] = bool(pd_pair_ts)
    out = {
        "formulation": (
            "For t>=0, d=1,d'=2,g=2,m=3(5+32t),m'=3(1+6t) "
            "is an unbounded exact one-hop family with gcd(m,m')=carry=3."
        ),
        "bounds": {
            "t_max": args.t_max,
            "pd_t_max": args.pd_t_max,
            "hop_cap": args.hop_cap,
        },
        "checks": checks,
        "mutation_controls": controls,
        "local_family_count": args.t_max + 1,
        "first_seed": 29,
        "last_seed": 29 + 192 * args.t_max,
        "pd_scan": {
            "tested": args.pd_t_max + 1,
            "capped_t": capped_ts,
            "consecutive_pd_pair_count": len(pd_pair_ts),
            "first_20_t": pd_pair_ts[:20],
            "last_20_t": pd_pair_ts[-20:],
            "largest_t": pd_pair_ts[-1] if pd_pair_ts else None,
            "largest_seed": (
                29 + 192 * pd_pair_ts[-1] if pd_pair_ts else None
            ),
        },
    }
    ok = all(checks.values()) and all(controls.values())
    out["all_pass"] = ok
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    for name, good in checks.items():
        print(f"{'PASS' if good else 'FAIL'} check {name}")
    for name, fired in controls.items():
        print(f"{'PASS' if fired else 'FAIL'} mutation {name}")
    print(
        "COUNTS",
        json.dumps(
            {
                "local_family": args.t_max + 1,
                "pd_tested": args.pd_t_max + 1,
                "pd_pairs": len(pd_pair_ts),
                "capped": len(capped_ts),
            },
            sort_keys=True,
        ),
    )
    print("PD_FIRST_20", json.dumps(pd_pair_ts[:20]))
    print("PD_LAST_20", json.dumps(pd_pair_ts[-20:]))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
