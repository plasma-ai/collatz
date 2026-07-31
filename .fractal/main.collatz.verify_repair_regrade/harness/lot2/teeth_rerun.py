#!/usr/bin/env python3
"""Reinvoke and normalize all eight frozen lot-2 mutation witnesses.

This is a provenance producer for REPORT.md's quoted witness block, not an
independent proof leg.  It loads the pinned executable by explicit path,
re-runs every family at the minimum depth that reaches all eight teeth, and
prints a stable exact-integer block.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--frozen-main", type=Path, required=True)
    args = ap.parse_args()
    path = args.frozen_main.resolve()
    spec = importlib.util.spec_from_file_location("frozen_lot2_main", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    mod.CHECKS.clear()
    mod.MUTATIONS.clear()
    depths = mod.greedy_depths(102)
    mod.family_a()
    mod.family_b(depths, 100)
    mod.families_cdg(depths, 100)
    mod.family_e()
    mod.family_f(100)
    mod.family_h(depths, 100)
    if len(mod.MUTATIONS) != 8:
        raise AssertionError(f"expected 8 teeth, got {len(mod.MUTATIONS)}")

    witnesses = [item["witness"] for item in mod.MUTATIONS]
    expected = [
        {"P": 9, "Q": 4, "C": 5, "r": 3, "s": 8},
        {"mutant_prefix": [2] * 10},
        {"N": 100, "endpoint_parities": [0, 1]},
        {"N": 74, "z_bits": 235, "twin_residue": 1, "circular_residue": 1},
        {"seed": 17, "conductor": 139},
        {"N": 100, "seed_floor": 1},
        {"even_jump_at_low_lift_index": 74},
        {"rbar75_bits": 224, "H75": 224, "is_allones": False},
    ]
    if witnesses != expected:
        raise AssertionError(f"witness drift:\nactual={witnesses!r}\nexpected={expected!r}")

    print("1: P=9,Q=4,C=5,r=3,s=8 (reversed delta*r)")
    print("2: reversed greedy prefix [2,2,2,2,2,2,2,2,2,2]")
    print("3: endpoint parities [0,1]")
    print("4: N=74, twin residue=1, circular residue=1")
    print("5: twin seed=17, conductor=139, zero residue")
    print("6: all-depth-one N=100, seed floor=1")
    print("7: even jump at low-lift index 74")
    print("8: H75=224 and rbar_75 is not all ones")
    print("TOTAL 8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
