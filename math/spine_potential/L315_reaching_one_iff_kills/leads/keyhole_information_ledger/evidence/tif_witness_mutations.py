#!/usr/bin/env python3
"""Scratch-copy mutation audit for candidate/evidence/tif_witness.py.

Each mutation falsifies content guarded by one named check.  A successful
audit requires a nonzero exit and the named failure text in the output.
The original driver is never edited.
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
        "name": "diagonal-agree",
        "old": "target = 1 - wn[p]",
        "new": "target = wn[p]",
        "only": "diagonal",
        "failure": "CHK-TIF-DIAGONAL-CERTIFICATES: FAIL",
    },
    {
        "name": "carry-sign-site",
        "old": "carry = (3 ** bit) * carry + bit * (1 << n)",
        "new": "carry = (3 ** bit) * carry - bit * (1 << n)",
        "only": "cylinder",
        "failure": "CHK-TIF-PREFIX-CYLINDER: FAIL",
    },
    {
        "name": "h1-schedule-flattened",
        "old": "def run_length(j: int) -> int:\n    return j + 2",
        "new": "def run_length(j: int) -> int:\n    return 3",
        "only": "pd_h1",
        "failure": "CHK-TIF-PD-H1: FAIL",
    },
    {
        "name": "future-bound-sign",
        "old": "ub_future = 3 * run_length(built[\"blocks\"] + 2) - 2 * len(w)",
        "new": "ub_future = 3 * run_length(built[\"blocks\"] + 2) + 2 * len(w)",
        "only": "pd_h1",
        "failure": "pd decision undecidable",
    },
    {
        "name": "oneinf-sign",
        "old": "nu = Fraction(-((1 << A) + carry), 3 ** ones)",
        "new": "nu = Fraction(((1 << A) + carry), 3 ** ones)",
        "only": "oneinf",
        "failure": "CHK-TIF-ONEINF-GENERAL-A: FAIL",
    },
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("tif_mutation_results.json"),
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = (Path(__file__).with_name("tif_witness.py")).read_text()
    results = []
    overall = True
    for mutation in MUTATIONS:
        if mutation["old"] not in source:
            print(f"MUTATION {mutation['name']}: SITE NOT FOUND")
            return 2
        changed = source.replace(mutation["old"], mutation["new"])
        with tempfile.TemporaryDirectory(prefix="tif_mutation_") as tmp:
            tmp_path = Path(tmp)
            driver = tmp_path / "tif_witness.py"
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
