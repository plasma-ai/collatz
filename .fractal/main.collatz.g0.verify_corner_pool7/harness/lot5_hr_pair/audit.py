#!/usr/bin/env python3
"""Adjudicating driver for the six independent lot-5 verifier legs."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--scratch", required=True, type=Path)
    args = ap.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=False)
    here = Path(__file__).resolve().parent
    py = sys.executable
    legs = [
        (
            "restatement",
            [
                py,
                str(here / "restatement_fidelity.py"),
                "--root",
                str(args.root),
            ],
        ),
        ("reframing", [py, str(here / "reframing.py")]),
        ("norm_crossover", [py, str(here / "norm_crossover.py")]),
        ("secondary", [py, str(here / "secondary.py")]),
        (
            "engine_screen",
            [
                py,
                str(here / "engine_screening.py"),
                "--root",
                str(args.root),
                "--scratch",
                str(args.scratch / "engine"),
                "--summary",
                str(args.scratch / "engine_summary.json"),
            ],
        ),
        ("dependency", [py, str(here / "dependency_inventory.py")]),
    ]
    findings = 0
    for name, command in legs:
        result = subprocess.run(
            command,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
            timeout=1200,
        )
        (args.scratch / f"{name}.out").write_text(result.stdout)
        print(f"=== LEG {name} ===")
        print(result.stdout, end="")
        if result.returncode:
            raise AssertionError(f"verifier leg {name} exited {result.returncode}")
        findings += sum(line.startswith("FINDING ") for line in result.stdout.splitlines())

    summary = json.loads((args.scratch / "engine_summary.json").read_text())
    if len(summary["accepted"]) != 13 or summary["rejected"]:
        raise AssertionError(f"engine-screen summary moved: {summary}")
    if findings != 10:
        raise AssertionError(f"finding-line inventory is {findings}, not 10")
    print(
        "AUDIT PASS legs=6 findings=10 engine_false_content_acceptances=13 "
        "controls_required=13"
    )
    print("VERDICT refuted-as-stated")


if __name__ == "__main__":
    main()
