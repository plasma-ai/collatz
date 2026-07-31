#!/usr/bin/env python3
"""Run every lot-4 independent/finding leg and require all controls to flip."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
NODE_REL = Path(".fractal/main.collatz.g0.verify_de_pool5")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    args = parser.parse_args()
    frozen = str(Path(args.frozen_root).resolve())
    cases = [
        ("Renewal/DE(b)/2-tail mathematics", "renewal_obstruction.py", [], 0),
        (
            "Theorem-R off-by-one control",
            "renewal_obstruction.py",
            ["--control", "renewal_plus_one"],
            1,
        ),
        (
            "DE(b) dropped-level control",
            "renewal_obstruction.py",
            ["--control", "drop_level_8"],
            1,
        ),
        (
            "2-tail killing-level control",
            "renewal_obstruction.py",
            ["--control", "kill_949"],
            1,
        ),
        ("Residue 3/2-threshold finding", "residue_rate.py", [], 0),
        (
            "Self-repairing-period control",
            "residue_rate.py",
            ["--control", "self_repairing_period"],
            1,
        ),
        (
            "Theorem-R certified-CF cap finding",
            "renewal_cap.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Theorem-R planted length gate",
            "renewal_cap.py",
            [
                "--frozen-root",
                frozen,
                "--control",
                "repair_length_gate",
            ],
            1,
        ),
        ("H4 level-free mathematics", "h4_exact.py", [], 0),
        (
            "H4 wrong-sign control",
            "h4_exact.py",
            ["--control", "wrong_sign"],
            1,
        ),
        (
            "H4 false-uniformity control",
            "h4_exact.py",
            ["--control", "exception_uniform"],
            1,
        ),
        (
            "H4 invalid-tie control",
            "h4_exact.py",
            ["--control", "admit_invalid_ties"],
            1,
        ),
        ("Adjacent-window mathematics", "delta_exact.py", [], 0),
        (
            "Delta strengthened-target control",
            "delta_exact.py",
            ["--control", "target_21000"],
            1,
        ),
        (
            "F0 obsolete-plus2 control",
            "delta_exact.py",
            ["--control", "pretend_plus2_exact"],
            1,
        ),
        ("Fixed-horizon mathematics", "fixed_exact.py", [], 0),
        (
            "Fixed-horizon undercut-k control",
            "fixed_exact.py",
            ["--control", "undercut_k3"],
            1,
        ),
        (
            "Tail-gcd overclaim control",
            "fixed_exact.py",
            ["--control", "all_tails_coprime"],
            1,
        ),
        (
            "H4 attribution + obstruction-scope findings",
            "source_fidelity.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "H4 attribution planted repair",
            "source_fidelity.py",
            [
                "--frozen-root",
                frozen,
                "--control",
                "repair_h4_description",
            ],
            1,
        ),
        (
            "Obstruction statement planted qualifier",
            "source_fidelity.py",
            [
                "--frozen-root",
                frozen,
                "--control",
                "qualify_obstruction",
            ],
            1,
        ),
        (
            "DE(b) missing-gate finding",
            "certificate_gate.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "DE(b) planted gate repair",
            "certificate_gate.py",
            [
                "--frozen-root",
                frozen,
                "--control",
                "repair_gate",
            ],
            1,
        ),
        (
            "Certified-CF cap-truncation finding",
            "certified_cap.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Certified-CF planted length gate",
            "certified_cap.py",
            [
                "--frozen-root",
                frozen,
                "--control",
                "repair_length_gate",
            ],
            1,
        ),
    ]

    failures: list[str] = []
    clean_or_finding = 0
    controls = 0
    for label, script, case_args, expected_class in cases:
        command = [sys.executable, str(HERE / script), *case_args]
        display_args = [
            str(NODE_REL / "tmp/frozen") if item == frozen else item
            for item in case_args
        ]
        display = [
            str(NODE_REL / "tmp/venv/bin/python"),
            str(NODE_REL / "harness/lot4" / script),
            *display_args,
        ]
        print("=" * 78)
        print(f"CASE: {label}")
        print("COMMAND:", " ".join(display))
        result = subprocess.run(
            command,
            cwd=HERE,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=300,
            check=False,
        )
        print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
        actual_class = 0 if result.returncode == 0 else 1
        ok = actual_class == expected_class
        expected = "zero" if expected_class == 0 else "nonzero"
        print(
            f"RUNNER VERDICT: {'PASS' if ok else 'FAIL'} — return code "
            f"{result.returncode}, expected {expected}"
        )
        if expected_class == 0:
            clean_or_finding += 1
        else:
            controls += 1
        if not ok:
            failures.append(label)

    print("=" * 78)
    if failures:
        print(f"LOT4 HARNESS FAILED: {failures}")
        return 1
    print(
        "LOT4 HARNESS PASSED: "
        f"{clean_or_finding}/{clean_or_finding} independent/finding legs "
        f"passed and {controls}/{controls} planted controls/repairs "
        "flipped to nonzero."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
