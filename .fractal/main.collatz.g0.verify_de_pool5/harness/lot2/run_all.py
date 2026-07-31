#!/usr/bin/env python3
"""Run the independent lot-2 legs and require every control to flip."""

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
        ("Selector mathematics", "selector_exact.py", [], 0),
        (
            "F0 planted +2 regression",
            "selector_exact.py",
            ["--control", "f0_plus2"],
            1,
        ),
        (
            "A-rule planted off-by-one",
            "selector_exact.py",
            ["--control", "a_too_small"],
            1,
        ),
        (
            "H4 planted uniform reading",
            "selector_exact.py",
            ["--control", "h4_uniform"],
            1,
        ),
        (
            "Frozen evidence-coverage finding",
            "evidence_coverage_gap.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Author-checker opposite-clause mutation",
            "checker_mutation.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Evidence-coverage planted repair",
            "evidence_coverage_gap.py",
            ["--frozen-root", frozen, "--control", "repaired"],
            1,
        ),
        (
            "Author-checker covered-clause control",
            "checker_mutation.py",
            [
                "--frozen-root",
                frozen,
                "--control",
                "covered_clause",
            ],
            1,
        ),
    ]
    failures: list[str] = []
    for label, script, case_args, expected_class in cases:
        command = [sys.executable, str(HERE / script), *case_args]
        display_args = [
            str(NODE_REL / "tmp/venv/bin/python"),
            str(NODE_REL / "harness/lot2" / script),
            *[
                str(NODE_REL / "tmp/frozen")
                if item == frozen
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
        ok = actual_class == expected_class
        expected = "zero" if expected_class == 0 else "nonzero"
        print(
            f"RUNNER VERDICT: {'PASS' if ok else 'FAIL'} — return code "
            f"{result.returncode}, expected {expected}"
        )
        if not ok:
            failures.append(label)
    print("=" * 78)
    if failures:
        print(f"LOT2 HARNESS FAILED: {failures}")
        return 1
    print(
        "LOT2 HARNESS PASSED: 3/3 clean/finding legs passed and "
        "5/5 planted controls/repairs flipped to nonzero."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
