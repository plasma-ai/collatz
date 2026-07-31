#!/usr/bin/env python3
"""Run every lot-5 leg and require every planted control to flip."""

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
        (
            "Independent table, identity, certificate, and envelope reconstruction",
            "cluster_exact.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Table strengthened-maximum control",
            "cluster_exact.py",
            ["--frozen-root", frozen, "--control", "table_max_73"],
            1,
        ),
        (
            "Dropped-last-carry control",
            "cluster_exact.py",
            ["--frozen-root", frozen, "--control", "drop_last_term"],
            1,
        ),
        (
            "Oversized-coefficient envelope control",
            "cluster_exact.py",
            ["--frozen-root", frozen, "--control", "coefficient_cap_500"],
            1,
        ),
        (
            "Cyclic every-site count finding",
            "cyclic_scope.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Fixed-cut wording repair control",
            "cyclic_scope.py",
            ["--frozen-root", frozen, "--control", "repair_interior_wording"],
            1,
        ),
        (
            "Width-independent H-bound finding",
            "generalization_attack.py",
            [],
            0,
        ),
        (
            "Three-move scope repair control",
            "generalization_attack.py",
            ["--control", "restrict_to_three_moves"],
            1,
        ),
        (
            "Envelope missing-exit-gate finding",
            "evidence_gate.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Envelope planted exit-gate repair",
            "evidence_gate.py",
            ["--frozen-root", frozen, "--control", "repair_exit_gate"],
            1,
        ),
        (
            "Per-site source-coverage finding",
            "source_coverage.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Per-site coverage-note repair control",
            "source_coverage.py",
            ["--frozen-root", frozen, "--control", "repair_coverage_note"],
            1,
        ),
    ]

    failures: list[str] = []
    clean_or_finding = 0
    controls = 0
    for label, script, case_args, expected_class in cases:
        command = [sys.executable, str(HERE / script), *case_args]
        display_args = [
            str(NODE_REL / "tmp/frozen/lot5") if item == frozen else item
            for item in case_args
        ]
        display = [
            str(NODE_REL / "tmp/venv/bin/python"),
            str(NODE_REL / "harness/lot5" / script),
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
            timeout=180,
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
        print(f"LOT5 HARNESS FAILED: {failures}")
        return 1
    print(
        "LOT5 HARNESS PASSED: "
        f"{clean_or_finding}/{clean_or_finding} independent/finding legs "
        f"passed and {controls}/{controls} planted controls/repairs "
        "flipped to nonzero."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
