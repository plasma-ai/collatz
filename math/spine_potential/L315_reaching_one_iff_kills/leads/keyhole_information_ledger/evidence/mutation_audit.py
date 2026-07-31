#!/usr/bin/env python3
"""Scratch-copy mutation audit for candidate/evidence/main.py.

Each mutation falsifies content guarded by one named check.  A successful
audit requires a nonzero exit and that named check as the first reported
failure.  The original driver is never edited.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = (
    {
        "name": "lift-residue",
        "old": "EXPECTED_LIFT_R1_8 = 198",
        "new": "EXPECTED_LIFT_R1_8 = 199",
        "only": "lift",
        "failure": "CHK-LIFT-COLLISION: FAIL",
    },
    {
        "name": "cross-fiber-maximum",
        "old": "EXPECTED_CROSS_MAX = 115_461",
        "new": "EXPECTED_CROSS_MAX = 115_462",
        "only": "cross",
        "failure": "CHK-CROSS-RUNG-FIBERS: FAIL",
    },
    {
        "name": "all-threshold-ambiguity",
        "old": "EXPECTED_AMBIGUOUS_STREAMS_19 = 2_020",
        "new": "EXPECTED_AMBIGUOUS_STREAMS_19 = 2_019",
        "only": "all_threshold",
        "failure": "CHK-ALL-THRESHOLD-FIBERS: FAIL",
    },
    {
        "name": "single-threshold-class-count",
        "old": "EXPECTED_SINGLE_SIGNATURES_19 = 67",
        "new": "EXPECTED_SINGLE_SIGNATURES_19 = 66",
        "only": "single_threshold",
        "failure": "CHK-SINGLE-THRESHOLD-CLASSES: FAIL",
    },
    {
        "name": "sheet-table",
        "old": "(84, 53): False,",
        "new": "(84, 53): True,",
        "only": "sheet",
        "failure": "CHK-SHEET-CRITERION: FAIL",
    },
    {
        "name": "deep-anchor-witness",
        "old": "DEEP_WITNESS = {5: 7, 6: 7, 7: 7, 8: 11}",
        "new": "DEEP_WITNESS = {5: 7, 6: 7, 7: 7, 8: 1}",
        "only": "deep_anchor",
        "failure": "CHK-DEEP-ANCHOR-CERTIFICATE: FAIL",
    },
    {
        "name": "carry-sign-site",
        "old": "carry = (3**bit) * carry + bit * (1 << n)",
        "new": "carry = (3**bit) * carry - bit * (1 << n)",
        "only": "prefix",
        "failure": "CHK-PREFIX-BIJECTION: FAIL",
    },
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("mutation_results.json"),
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source_path = Path(__file__).with_name("main.py")
    source = source_path.read_text()
    results = []
    overall = True
    for mutation in MUTATIONS:
        if source.count(mutation["old"]) != 1:
            print(f"{mutation['name']}: source anchor is not unique")
            return 2
        changed = source.replace(mutation["old"], mutation["new"])
        with tempfile.TemporaryDirectory(prefix="keyhole_mutation_") as tmp:
            tmp_path = Path(tmp)
            driver = tmp_path / "main.py"
            driver.write_text(changed)
            proc = subprocess.run(
                [
                    sys.executable,
                    str(driver),
                    "--only",
                    mutation["only"],
                    "--output-dir",
                    str(tmp_path / "output"),
                ],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                check=False,
            )
        killed = proc.returncode != 0 and mutation["failure"] in proc.stdout
        overall &= killed
        results.append({
            "mutation": mutation["name"],
            "returncode": proc.returncode,
            "expected_failure": mutation["failure"],
            "killed_at_named_check": killed,
            "output": proc.stdout,
        })
        print(f"MUTATION {mutation['name']}: {'KILLED' if killed else 'SURVIVED'}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    if not overall:
        return 1
    print(f"ALL {len(MUTATIONS)} MUTATIONS KILLED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
