#!/usr/bin/env python3
"""Self-contained exact FD-2 evidence driver (stdlib only)."""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path


def slab_census() -> dict[str, object]:
    d, dp, p = 7153, 13, 1705
    inv = pow(dp, -1, d)
    orbit: list[int] = []
    hlog: dict[int, int] = {}
    x = inv
    for off in range(p):
        orbit.append(x)
        hlog[x] = off
        x = 2 * x % d
    assert x == inv and len(hlog) == p
    labels = []
    for q in (1, 13, 139):
        for beta in range(12):
            w = q * 3**beta
            labels.append((w, hlog[w * inv % d]))
    assert len(labels) == 36

    slabs = {s: set() for s in range(61)}
    next_replica_min_bits = 10**9
    for off, y in enumerate(orbit):
        for w, base in labels:
            t = (off - base) % p
            lam = (dp * y - w * (1 << t)) // (d * dp)
            bits = abs(lam).bit_length()
            if bits <= 60:
                slabs[bits].add(off)
            lam_next = (dp * y - w * (1 << (t + p))) // (d * dp)
            next_replica_min_bits = min(next_replica_min_bits, abs(lam_next).bit_length())
    counts = {str(s): len(slabs[s]) for s in range(61)}
    assert counts["0"] == 176
    assert all(counts[str(s)] == 28 for s in range(9, 61))
    assert max(counts[str(s)] for s in range(2, 61)) <= 2 * len(labels)
    assert next_replica_min_bits > 60
    return {
        "rung": {"A": 19, "K": 12, "D": d, "D_prev": dp, "P": p},
        "label_count": len(labels),
        "selection_independent_cap": 2 * len(labels),
        "slab_counts_0_through_60": counts,
        "next_replica_min_bits": next_replica_min_bits,
        "registered": {
            "slab_0": counts["0"],
            "slabs_9_through_60_all": 28,
            "fraction": "28/1705",
        },
    }


def floor_rows() -> list[dict[str, object]]:
    specs = (
        (46, 29, 36_215_055_468, 63, 174, "3.3e6", "2.1e4"),
        (84, 53, 1_146_192_361_748_037_144_810, 134, 424, "2.0e16", "2.6e9"),
    )
    rows = []
    for a, k, p, rho, labels, displayed, displayed_sqrt in specs:
        exact = Fraction(p, rho * labels) - 1
        ceil_floor = (exact.numerator + exact.denominator - 1) // exact.denominator
        sqrt_scale = math.sqrt(math.log2(3) * p / (2 * rho))
        if (a, k) == (46, 29):
            assert ceil_floor == 3_303_690 and 20_000 < sqrt_scale < 22_000
        else:
            assert ceil_floor == 20_173_760_239_158_637 and 2.5e9 < sqrt_scale < 2.7e9
        rows.append(
            {
                "rung": [a, k],
                "P": p,
                "rho": rho,
                "all_coset_label_overcount": labels,
                "T_floor_exact_fraction": f"{exact.numerator}/{exact.denominator}",
                "T_floor_ceiling_integer": ceil_floor,
                "displayed_exponent_floor_bits": displayed,
                "two_exponent_sqrt_scale_bits": sqrt_scale,
                "displayed_two_exponent_scale_bits": displayed_sqrt,
            }
        )
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certificate", type=Path)
    args = ap.parse_args()
    slabs = slab_census()
    floors = floor_rows()
    coefficient = math.log2(3)
    assert coefficient > 1.52
    data = {
        "probe": "FD-2 selection-independent slab and cardinality floors",
        "arithmetic": "exact integers/fractions; floats only for displayed sqrt scales",
        "bounds": {"offsets": 1705, "labels": 36, "slabs": [0, 60], "replicas_checked": [0, 1]},
        "slab_census": slabs,
        "cardinality_floors": floors,
        "information_wall": {
            "exact_coefficient_log2_3": coefficient,
            "registered_conservative_coefficient": 1.52,
            "exact_implies_registered_coarse_form": coefficient > 1.52,
        },
        "verdict": "FD2_RECORD_REPRODUCED",
    }
    payload = json.dumps(data, indent=2, sort_keys=True) + "\n"
    if args.certificate:
        args.certificate.write_text(payload)
    counts = slabs["slab_counts_0_through_60"]
    print(
        f"slab0={counts['0']} slabs9..60={sorted({counts[str(s)] for s in range(9,61)})} "
        f"cap={slabs['selection_independent_cap']} next_replica_min_bits={slabs['next_replica_min_bits']}"
    )
    for row in floors:
        print(
            f"rung={tuple(row['rung'])} exact_ceiling={row['T_floor_ceiling_integer']} "
            f"display={row['displayed_exponent_floor_bits']} "
            f"sqrt={row['two_exponent_sqrt_scale_bits']:.6g} "
            f"sqrt_display={row['displayed_two_exponent_scale_bits']}"
        )
    print(f"log2(3)={coefficient:.12f} > 1.52")
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
