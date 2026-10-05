#!/usr/bin/env python3
"""Mutation audit for floor_tape_probe.py.

Each mutation falsifies one asserted content item.  The audit succeeds only
when every mutant exits nonzero and its first relevant failure names the
expected check.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


MUTATIONS = [
    {
        "name": "weld_count",
        "old": "EXPECTED_WELD_19 = 249_944",
        "new": "EXPECTED_WELD_19 = 249_945",
        "failure": "FAIL weld_known_249944",
    },
    {
        "name": "twin_sign",
        "old": "TWIN_SIGN = -1",
        "new": "TWIN_SIGN = +1",
        "failure": "FAIL twin_negation_A8",
    },
    {
        "name": "critical_threshold",
        "old": "CRITICAL_CONVERGENCE_CUTOFF = 1",
        "new": "CRITICAL_CONVERGENCE_CUTOFF = 2",
        "failure": "FAIL critical_classification_threshold",
    },
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output" / "mutation_output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    source_path = Path(__file__).with_name("floor_tape_probe.py")
    source = source_path.read_text(encoding="utf-8")
    verdicts = []
    for mutation in MUTATIONS:
        if source.count(mutation["old"]) != 1:
            raise AssertionError(
                f"mutation anchor {mutation['name']} occurs "
                f"{source.count(mutation['old'])} times"
            )
        mutant = source.replace(mutation["old"], mutation["new"])
        mutant_path = args.output_dir / f"mutant_{mutation['name']}.py"
        mutant_path.write_text(mutant, encoding="utf-8")
        run_dir = args.output_dir / f"run_{mutation['name']}"
        proc = subprocess.run(
            [sys.executable, str(mutant_path), "--output-dir", str(run_dir)],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
        log_path = args.output_dir / f"{mutation['name']}.log"
        log_path.write_text(proc.stdout, encoding="utf-8")
        caught = proc.returncode != 0 and mutation["failure"] in proc.stdout
        if not caught:
            raise AssertionError(
                f"mutation {mutation['name']} was not caught at "
                f"{mutation['failure']} (rc={proc.returncode}); see {log_path}"
            )
        print(
            f"PASS mutation_{mutation['name']}: rc={proc.returncode}, "
            f"caught at {mutation['failure']}"
        )
        verdicts.append(
            {
                "name": mutation["name"],
                "returncode": proc.returncode,
                "expected_failure": mutation["failure"],
                "log": log_path.name,
                "caught": True,
            }
        )

    result = {"mutations": verdicts, "verdict": "ALL MUTATIONS CAUGHT"}
    (args.output_dir / "results.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print("VERDICT ALL MUTATIONS CAUGHT")


if __name__ == "__main__":
    main()
