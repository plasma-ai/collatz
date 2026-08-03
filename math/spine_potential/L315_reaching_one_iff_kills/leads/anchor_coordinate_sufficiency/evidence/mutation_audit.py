#!/usr/bin/env python3
"""Fail-closed planted-mutation audit for the anchor-coordinate evidence."""

from __future__ import annotations
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
MUTATIONS = (
    ("anchor", "deposit_wrong_power", "replace 2^d by 2^(d+1) in the block deposit"),
    ("anchor", "rep_shift", "invert 2^(N+1) instead of 2^N modulo 3^D"),
    ("anchor", "cylinder_wrong_sign", "use +c instead of -c for the prefix cylinder"),
    ("horn", "horn_wrong_scale", "add a spurious clock step to the missing-horn word"),
    ("horn", "horn_accepts_h2", "pretend the missing-horn tail satisfies H2_V"),
    ("b1", "master_drop_carry", "delete c_j from MASTER"),
    ("b1", "factor_drop_bank", "delete the even-step bank from the anchor factorization"),
    ("b1", "rep_shift_actual", "shift the realized least representative by one"),
    ("cycle", "cycle_drop_terminal", "drop the final +1 contribution from c_w"),
    ("cycle", "rotation_wrong_sign", "reverse the conductor term in the rotation identity"),
    ("cycle", "trivial_one_phase", "omit one phase of the trivial (10)-power"),
    ("sign", "twin_plus_map", "simulate the minus-lane witnesses with +1"),
    ("sign", "sign_truncated_decider", "replace integer powers by the 1.5849 truncation"),
    ("split", "split_rep_shift", "invert 2^(N+1) instead of 2^N modulo 3^D"),
    ("split", "split_floor_raised", "raise the nu floor to 2 (the census attains 1)"),
    ("cylinder", "cylinder_modulus_raised", "test cylinder membership mod 2^(N+1)"),
    ("cylinder", "cylinder_parity_flipped", "flip the parity nu is required to run"),
    ("gamma", "gamma_drop_increment", "drop the (1-(2/3)^d) factor from the increment"),
    ("gamma", "gamma_ledger_off_by_one", "halve the inverse-scale bound on the increment"),
    ("realizer", "realizer_endpoint_shift", "shift nu by one before the membership test"),
    ("realizer", "realizer_drop_nesting", "demand a 3-fold factor in the cylinder nesting"),
    ("cyclepair", "cyclepair_trivial_negated", "negate the trivial-word classifier"),
    ("cyclepair", "cyclepair_parity_flipped", "flip the parity word the realizer must run"),
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_file", nargs="?", type=Path,
                        default=HERE / "output/mutation_audit.json")
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    rows = []
    with tempfile.TemporaryDirectory(prefix="anchor-coordinate-mutations-") as td:
        for i, (check, mutation, purpose) in enumerate(MUTATIONS):
            cmd = [sys.executable, str(HERE / "main.py"), str(Path(td) / f"m{i}"),
                   "--only", check, "--mutation", mutation, "--skip-mutations"]
            if args.quick:
                cmd.append("--quick")
            proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
            caught = proc.returncode != 0 and any(
                line.startswith("FAIL") for line in proc.stdout.splitlines())
            if not caught:
                print(f"FAIL mutation survived: {mutation}")
                print(proc.stdout, end="")
                print(proc.stderr, end="", file=sys.stderr)
                return 1
            failure = next(line for line in proc.stdout.splitlines() if line.startswith("FAIL"))
            rows.append({"check": check, "mutation": mutation, "purpose": purpose,
                         "caught": True, "failure_line": failure})
            print(f"PASS mutation {mutation} died in {check}")
    args.output_file.parent.mkdir(parents=True, exist_ok=True)
    args.output_file.write_text(json.dumps({"mutations": rows}, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
