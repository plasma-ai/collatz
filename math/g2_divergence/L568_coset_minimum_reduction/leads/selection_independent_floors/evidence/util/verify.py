#!/usr/bin/env python3
"""Independent recomputation verifier for FD-2."""

from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path


def independent_slabs() -> dict[int, int]:
    d, dp, p = 7153, 13, 1705
    inv = pow(dp, -1, d)
    vals = []
    x = inv
    for _ in range(p):
        vals.append(x)
        x = 2 * x % d
    position = {y: off for off, y in enumerate(vals)}
    labels = [(q * 3**b, position[(q * 3**b) * inv % d]) for q in (1, 13, 139) for b in range(12)]
    result = {s: set() for s in range(61)}
    for off in range(p):
        y = vals[off]
        for w, origin in labels:
            t = (off - origin) % p
            s = abs((dp * y - w * 2**t) // (d * dp)).bit_length()
            if s <= 60:
                result[s].add(off)
    return {s: len(v) for s, v in result.items()}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("certificate", type=Path)
    args = ap.parse_args()
    data = json.loads(args.certificate.read_text())
    saved = {int(k): v for k, v in data["slab_census"]["slab_counts_0_through_60"].items()}
    fresh = independent_slabs()
    floors = data["cardinality_floors"]
    exact_46 = Fraction(36_215_055_468, 63 * 174) - 1
    exact_84 = Fraction(1_146_192_361_748_037_144_810, 134 * 424) - 1
    checks = [
        ("verdict", data["verdict"] == "FD2_RECORD_REPRODUCED"),
        ("full slab vector", fresh == saved),
        ("slab zero", fresh[0] == 176),
        ("stable slabs", all(fresh[s] == 28 for s in range(9, 61))),
        ("selection cap for s>=2", max(fresh[s] for s in range(2, 61)) <= 72),
        ("46 exact fraction", floors[0]["T_floor_exact_fraction"] == f"{exact_46.numerator}/{exact_46.denominator}"),
        ("46 ceiling", floors[0]["T_floor_ceiling_integer"] == math.ceil(exact_46)),
        ("84 exact fraction", floors[1]["T_floor_exact_fraction"] == f"{exact_84.numerator}/{exact_84.denominator}"),
        ("84 ceiling", floors[1]["T_floor_ceiling_integer"] == math.ceil(exact_84)),
        ("coarse coefficient", data["information_wall"]["exact_coefficient_log2_3"] > 1.52),
    ]
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} {label}")
    good = all(ok for _, ok in checks)
    print(f"VERIFIER={'PASS' if good else 'FAIL'} checks={len(checks)}")
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
