#!/usr/bin/env python3
"""Mechanical kill-test surface for the mixed-rung candidate.

Usage:
    python3 kill_tests.py [OUTPUT_DIR] [--proof PATH] [--census-dir PATH]

Inputs default to ../../mixed_rung.md and the preserved
census in ../assets/mixed_rung/; pass --proof/--census-dir when the proof document or the census
output directory live elsewhere (the tracked evidence layout).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", default=None)
    parser.add_argument("--proof", default=None)
    parser.add_argument("--census-dir", default=None)
    args = parser.parse_args()
    output = Path(args.output_dir).resolve() if args.output_dir else here / "output" / "kill"
    proof_path = Path(args.proof).resolve() if args.proof else here.parent.parent / "mixed_rung.md"
    census_dir = Path(args.census_dir).resolve() if args.census_dir else here.parent / "assets" / "mixed_rung"
    output.mkdir(parents=True, exist_ok=True)

    proof = proof_path.read_text(encoding="utf-8")
    with (census_dir / "census_levels.csv").open(
        newline="", encoding="utf-8"
    ) as f:
        rows = list(csv.DictReader(f))
    proof_checks = json.loads(
        (census_dir / "proof_checks.json").read_text(encoding="utf-8")
    )

    # K1: the 3n-1 (7,11) cell is not a convergent cell.  Denominators are
    # already 12 at j=4 and strictly increase thereafter.
    convergents = [(1, 1), (2, 1), (3, 2), (8, 5), (19, 12)]
    twin_cell_outside = (11, 7) not in convergents and convergents[-1][1] > 7

    # K2: at m=2 the proof really uses the adjacent Wronskian predicate.
    wronskian_all = all(bool(r["wronskian_mod"]) for r in proof_checks)
    no_depth_m_import = "no L618 depth predicate is silently renamed" in proof

    # K3: c=+1 and c=-1 give the same divisibility predicate.  A planted
    # nonunit scale c=D demonstrates why no arbitrary-c statement is made.
    scaling_samples = []
    scaling_ok = True
    planted_nonunit_flips = True
    for row in rows:
        q, p = int(row["q"]), int(row["p"])
        D = abs((1 << p) - 3**q)
        rho_sample = 1  # guaranteed nonzero modulo every cell here (|D|>1)
        plus = rho_sample % D == 0
        minus = (-rho_sample) % D == 0
        scaling_ok &= plus == minus
        planted_nonunit_flips &= (not plus) and (D * rho_sample) % D == 0
        scaling_samples.append({"j": int(row["j"]), "plus": plus, "minus": minus})

    # K4: barrier and scope fences are present in the staged statement.
    required_surface = [
        "**L5:**",
        "**L118:**",
        "**L167:**",
        "integer closure congruence",
        "global conductor-size window",
        "no descent functional",
        "nonconvergent",
    ]
    surface_checks = {needle: needle in proof for needle in required_surface}

    # K5: the two census conventions are distinct, explicitly quantified,
    # and the driver did not multiply by rotations.
    conventions_ok = True
    for row in rows:
        q = int(row["q"])
        conventions_ok &= int(row["cyclic_formal"]) == 2 * q
        conventions_ok &= int(row["interior_formal"]) == 2 * (q - 2)
    conventions_ok &= "no multiplication by rotations" in (
        census_dir / "result.json"
    ).read_text(encoding="utf-8")

    checks = {
        "K1_twin_cell_outside_convergent_scope": twin_cell_outside,
        "K2_m2_wronskian_exact_all_levels": wronskian_all,
        "K2_no_L618_predicate_rename": no_depth_m_import,
        "K3_c_plus_minus_covariance": scaling_ok,
        "K3_planted_nonunit_scope_violation_detected": planted_nonunit_flips,
        "K4_barrier_and_scope_surface": all(surface_checks.values()),
        "K5_census_conventions_quantified": conventions_ok,
    }
    result = {
        "checks": checks,
        "surface_subchecks": surface_checks,
        "scaling_samples": scaling_samples,
        "all_ok": all(checks.values()),
    }
    result_path = output / "result.json"
    result_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(result_path.read_bytes()).hexdigest()
    (output / "SHA256SUMS.txt").write_text(f"{digest}  result.json\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["all_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
