#!/usr/bin/env python3
"""Adjudicating driver for all eight lot-4 attack legs."""

from __future__ import annotations

import argparse
import json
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
    python = sys.executable
    payload = args.root / EVIDENCE_REL / "demand_set_output.json"

    legs = [
        ("restatement", [python, str(here / "restatement_fidelity.py"),
                         "--root", str(args.root), "--generated", str(payload)]),
        ("theorem_D", [python, str(here / "theorem_d_equivalence.py")]),
        ("HR", [python, str(here / "hr_identities.py")]),
        ("WR", [python, str(here / "wr_expiration.py"), "--root", str(args.root)]),
        ("identity9", [python, str(here / "identity9_cp.py")]),
        ("CF", [python, str(here / "cf_digits_independent.py"),
                "--payload", str(payload)]),
        (
            "engine_screen",
            [
                python,
                str(here / "engine_screening.py"),
                "--root",
                str(args.root),
                "--scratch",
                str(args.scratch / "engine"),
                "--summary",
                str(args.scratch / "engine_summary.json"),
            ],
        ),
        ("dependency", [python, str(here / "dependency_inventory.py")]),
    ]
    for name, command in legs:
        result = subprocess.run(
            command,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
            timeout=600,
        )
        (args.scratch / f"{name}.out").write_text(result.stdout)
        print(f"=== LEG {name} ===")
        print(result.stdout, end="")
        if result.returncode != 0:
            raise AssertionError(f"attack leg failed unexpectedly: {name}")

    summary = json.loads((args.scratch / "engine_summary.json").read_text())
    expected_source = {
        "range_109",
        "drop_active_N_predicate",
        "wrong_late_CF_digit",
        "invalid_atanh_tail_underbound",
    }
    expected_payload = {
        "wrong_active_count",
        "wrong_maximum_determinant",
        "deleted_Cond3_failing_row_label",
        "fake_undecided_W",
        "wrong_direct_gcd_cross_check",
        "wrong_minimum_G_ratio",
    }
    if set(summary["source_accepted"]) != expected_source:
        raise AssertionError(f"source-screen classification moved: {summary}")
    if set(summary["payload_accepted"]) != expected_payload:
        raise AssertionError(f"payload-screen classification moved: {summary}")

    print(
        "AUDIT PASS legs=8 restatement_findings=2 "
        "engine_false_content_acceptances=10"
    )
    print("VERDICT refuted-as-stated")


if __name__ == "__main__":
    main()
