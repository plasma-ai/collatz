#!/usr/bin/env python3
"""Fail-closed planted-mutation audit for every top-level evidence check."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
MUTATIONS = (
    ("cycle", "cycle_drop_terminal", "affine carry loses the terminal +1 contribution"),
    ("cycle", "zero_one_phase", "one rotation of the trivial (10)-power is omitted"),
    ("cycle", "rotation_wrong_sign", "the conductor term in the rotation identity changes sign"),
    ("cycle", "floor_raised", "the recorded sharp census floor is raised by two"),
    ("cylinder", "cylinder_shift_carry", "each +1 carry is put one binary place too high"),
    ("cylinder", "cylinder_drop_identity_carry", "C_N is deleted from the cylinder identity"),
    ("cylinder", "nu_wrong_sign", "the 2-adic prefix residue uses +C_N instead of -C_N"),
    ("twin", "twin_plus_map", "the 3n-1 witnesses are simulated with +1"),
    ("twin", "twin_wrong_denominator", "the twin conductor sign is reversed"),
    ("sign", "sign_truncated_decider", "1.5849 replaces the integer power comparison"),
    ("rigidity", "ratio_scale_off_by_one", "the repetition scale is increased by one"),
    ("rigidity", "stratum_wrong_spread", "the k=1 spread is increased by one"),
    ("rigidity", "circle_drop_three", "the factor three is deleted from the circle law"),
    ("rigidity", "case1_margin_off_by_one", "the d=1 k=2 margin loses one"),
    ("rigidity", "case2_spread_drop_three", "the d>=2 k=2 spread loses its constant three"),
    ("rigidity", "closed_form_wrong_scale", "the d=1 residue ladder is doubled"),
    ("rigidity", "dichotomy_drop_branch_b", "the second zero-step branch is deleted"),
    ("rigidity", "family_min_wrong_power", "the extremal-family minimum uses 3^k"),
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_file", nargs="?", type=Path, default=HERE / "output" / "mutation_audit.json")
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    rows = []
    with tempfile.TemporaryDirectory(prefix="integrality-floor-mutations-") as td:
        root = Path(td)
        for index, (check, mutation, purpose) in enumerate(MUTATIONS):
            out = root / f"m{index}"
            cmd = [
                sys.executable,
                str(HERE / "main.py"),
                str(out),
                "--only",
                check,
                "--mutation",
                mutation,
                "--skip-mutations",
            ]
            if args.quick:
                cmd.append("--quick")
            proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
            caught = proc.returncode != 0 and "FAIL" in proc.stdout
            if not caught:
                print(f"FAIL mutation survived: {mutation}")
                print(proc.stdout, end="")
                print(proc.stderr, end="", file=sys.stderr)
                return 1
            rows.append(
                {
                    "check": check,
                    "mutation": mutation,
                    "purpose": purpose,
                    "caught": True,
                    "failure_line": next(line for line in proc.stdout.splitlines() if line.startswith("FAIL")),
                }
            )
            print(f"PASS mutation {mutation} died in {check}")
    args.output_file.parent.mkdir(parents=True, exist_ok=True)
    args.output_file.write_text(json.dumps({"mutations": rows}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
