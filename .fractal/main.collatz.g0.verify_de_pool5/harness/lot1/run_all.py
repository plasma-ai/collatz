#!/usr/bin/env python3
"""Run clean lot-1 legs and prove that each planted mutation flips."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
NODE_REL = Path(".fractal/main.collatz.g0.verify_de_pool5")
BASE_CASES = [
    ("S1 clean", "s1_exact.py", [], 0),
    ("S1 planted control", "s1_exact.py", ["--control", "x_constant_1"], 1),
    ("S2 clean", "s2_interval.py", [], 0),
    (
        "S2 planted control",
        "s2_interval.py",
        ["--control", "upper_offset_1"],
        1,
    ),
    ("Corollary D clean", "corollary_d.py", [], 0),
    (
        "Corollary D planted control",
        "corollary_d.py",
        ["--control", "eps_cap_5"],
        1,
    ),
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    args = parser.parse_args()
    frozen_root = str(Path(args.frozen_root).resolve())
    cases = BASE_CASES + [
        (
            "Evidence-clause gap",
            "evidence_gate_gap.py",
            ["--frozen-root", frozen_root],
            0,
        ),
        (
            "Evidence-clause planted repair",
            "evidence_gate_gap.py",
            ["--frozen-root", frozen_root, "--control", "exact_gate"],
            1,
        ),
    ]
    runner_failures = []
    for label, script, case_args, expected_class in cases:
        command = [sys.executable, str(HERE / script), *case_args]
        display_args = [
            str(NODE_REL / "tmp/venv/bin/python"),
            str(NODE_REL / "harness/lot1" / script),
            *[
                str(NODE_REL / "tmp/frozen")
                if item == frozen_root
                else item
                for item in case_args
            ],
        ]
        print("=" * 78)
        print(f"CASE: {label}")
        print("COMMAND:", " ".join(display_args))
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
        expected_text = "zero" if expected_class == 0 else "nonzero"
        ok = actual_class == expected_class
        print(
            f"RUNNER VERDICT: {'PASS' if ok else 'FAIL'} — return code "
            f"{result.returncode}, expected {expected_text}"
        )
        if not ok:
            runner_failures.append(label)
    print("=" * 78)
    if runner_failures:
        print(f"LOT1 HARNESS FAILED: {runner_failures}")
        return 1
    print(
        "LOT1 HARNESS PASSED: 4/4 clean/finding legs passed and "
        "4/4 planted controls/repairs flipped to nonzero."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
