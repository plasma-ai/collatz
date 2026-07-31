#!/usr/bin/env python3
"""Run verifier-planted negative controls; every case must exit nonzero."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from exact_common import EVIDENCE_REL


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--scratch", required=True, type=Path)
    args = parser.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=False)
    here = Path(__file__).resolve().parent
    payload = args.root / EVIDENCE_REL / "demand_set_output.json"
    python = sys.executable

    cases = [
        (
            "restatement_wrong_level_count",
            [python, str(here / "restatement_fidelity.py"), "--root", str(args.root),
             "--generated", str(payload), "--mutate-expected-levels"],
        ),
        (
            "theorem_D_wrong_extremal",
            [python, str(here / "theorem_d_equivalence.py"), "--mutate-max-to-min"],
        ),
        (
            "theorem_D_drop_CP",
            [python, str(here / "theorem_d_equivalence.py"), "--mutate-drop-cp"],
        ),
        (
            "HR_wrong_recurrence",
            [python, str(here / "hr_identities.py"), "--mutate-recurrence"],
        ),
        (
            "HR_wrong_Fibonacci",
            [python, str(here / "hr_identities.py"), "--mutate-fibonacci"],
        ),
        (
            "WR_wrong_coefficient",
            [python, str(here / "wr_expiration.py"), "--root", str(args.root),
             "--mutate-coefficient"],
        ),
        (
            "identity9_wrong_determinant",
            [python, str(here / "identity9_cp.py"), "--mutate-determinant"],
        ),
        (
            "identity9_wrong_example",
            [python, str(here / "identity9_cp.py"), "--mutate-example"],
        ),
        (
            "CF_wrong_digit",
            [python, str(here / "cf_digits_independent.py"), "--payload", str(payload),
             "--mutate-digit"],
        ),
        (
            "CF_invalid_tail_claim",
            [python, str(here / "cf_digits_independent.py"), "--payload", str(payload),
             "--mutate-tail-proof"],
        ),
        (
            "dependency_stale",
            [python, str(here / "dependency_inventory.py"), "--mutate-status"],
        ),
        (
            "screen_inventory",
            [
                python,
                str(here / "engine_screening.py"),
                "--root",
                str(args.root),
                "--scratch",
                str(args.scratch / "screen"),
                "--summary",
                str(args.scratch / "screen_summary.json"),
                "--mutate-screen",
            ],
        ),
    ]

    fired = 0
    for name, command in cases:
        result = subprocess.run(
            command,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
            timeout=300,
        )
        (args.scratch / f"{name}.out").write_text(result.stdout)
        if result.returncode == 0:
            raise AssertionError(f"verifier control did not fire: {name}")
        fired += 1
        last = result.stdout.strip().splitlines()[-1] if result.stdout.strip() else "<empty>"
        print(f"CONTROL FIRED name={name} rc={result.returncode} last={last}")
    print(f"CONTROLS PASS fired={fired}")


if __name__ == "__main__":
    main()
