#!/usr/bin/env python3
"""Mutation audit for the candidate-legal word probe.

Each planted control changes one content-bearing input.  The audit requires the
unmutated driver to exit zero and each mutant to exit nonzero with the named
check as its first relevant failure.  Outputs are written under --output-dir;
the construction artifacts used by the independent verifier are untouched.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys


EXPECTED = {
    "conductor": "FAIL  corner conductor divisibility",
    "gap": "FAIL  every L575 gap inequality",
    "live": "FAIL  rational fixed points lie in (T+2^58,X*)",
    "strip": "FAIL  deep-sweep strip (computational-evidence provenance only)",
    "witness": "FAIL  published demanded-residue witness",
}


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--driver",
        type=pathlib.Path,
        default=here / "candidate_legal_word_probe.py",
    )
    parser.add_argument(
        "--output-dir",
        type=pathlib.Path,
        default=here / "output" / "mutation_output",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    rows = []

    def run(control: str) -> subprocess.CompletedProcess[str]:
        destination = args.output_dir / control
        command = [
            sys.executable,
            str(args.driver),
            "--control",
            control,
            "--output-dir",
            str(destination),
        ]
        completed = subprocess.run(
            command,
            text=True,
            capture_output=True,
            check=False,
        )
        (args.output_dir / f"{control}.stdout").write_text(completed.stdout)
        (args.output_dir / f"{control}.stderr").write_text(completed.stderr)
        return completed

    baseline = run("none")
    baseline_ok = (
        baseline.returncode == 0
        and "22/22 checks passed" in baseline.stdout
    )
    rows.append(
        {
            "control": "none",
            "expected": "exit 0 and 22/22",
            "returncode": baseline.returncode,
            "pass": baseline_ok,
        }
    )
    print(
        f"{'PASS' if baseline_ok else 'FAIL'}  baseline exits zero  "
        f"returncode={baseline.returncode}"
    )

    for control, failure_text in EXPECTED.items():
        completed = run(control)
        ok = completed.returncode != 0 and failure_text in completed.stdout
        rows.append(
            {
                "control": control,
                "expected": failure_text,
                "returncode": completed.returncode,
                "pass": ok,
            }
        )
        print(
            f"{'PASS' if ok else 'FAIL'}  planted {control} control flips  "
            f"returncode={completed.returncode}"
        )

    passed = sum(bool(row["pass"]) for row in rows)
    report = {
        "outcome_label": "Computational evidence",
        "checks_passed": passed,
        "checks_total": len(rows),
        "checks": rows,
    }
    (args.output_dir / "mutation_result.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    print()
    print(f"{passed}/{len(rows)} mutation-audit checks passed")
    return 0 if passed == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
