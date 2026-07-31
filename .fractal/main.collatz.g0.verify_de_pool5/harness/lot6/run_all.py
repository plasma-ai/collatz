#!/usr/bin/env python3
"""Run every lot-6 leg and require every planted control to flip."""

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
            "Independent 135-pair exact reconstruction",
            "independent_math.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Strengthened factor-one control",
            "independent_math.py",
            ["--frozen-root", frozen, "--control", "tight_factor_one"],
            1,
        ),
        (
            "Perfect-matching parity-sentence finding",
            "parity_surface.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Parity-sentence repair control",
            "parity_surface.py",
            ["--frozen-root", frozen, "--control", "repair_matching_sentence"],
            1,
        ),
        (
            "Sandwich-coverage finding",
            "evidence_attack.py",
            ["--frozen-root", frozen, "--mode", "coverage"],
            0,
        ),
        (
            "All-row sandwich repair control",
            "evidence_attack.py",
            [
                "--frozen-root",
                frozen,
                "--mode",
                "coverage",
                "--control",
                "all_sandwich_rows",
            ],
            1,
        ),
        (
            "Missing exception-exit-gate finding",
            "evidence_attack.py",
            ["--frozen-root", frozen, "--mode", "nongating"],
            0,
        ),
        (
            "Installed exception-exit-gate control",
            "evidence_attack.py",
            [
                "--frozen-root",
                frozen,
                "--mode",
                "nongating",
                "--control",
                "install_exit_gate",
            ],
            1,
        ),
        (
            "Incomplete checksum-manifest finding",
            "evidence_attack.py",
            ["--frozen-root", frozen, "--mode", "manifest"],
            0,
        ),
        (
            "Present-only checksum-manifest repair control",
            "evidence_attack.py",
            [
                "--frozen-root",
                frozen,
                "--mode",
                "manifest",
                "--control",
                "present_only_manifest",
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
            str(NODE_REL / "tmp/frozen/lot6") if item == frozen else item
            for item in case_args
        ]
        display = [
            str(NODE_REL / "tmp/venv/bin/python"),
            str(NODE_REL / "harness/lot6" / script),
            *display_args,
        ]
        print("=" * 78)
        print(f"CASE: {label}")
        print("COMMAND:", " ".join(display))
        try:
            result = subprocess.run(
                command,
                cwd=HERE,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                timeout=300,
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            output = exc.stdout or ""
            if isinstance(output, bytes):
                output = output.decode(errors="replace")
            print(output, end="" if output.endswith("\n") else "\n")
            print("RUNNER VERDICT: FAIL — subprocess exceeded 300 seconds")
            failures.append(label)
            continue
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
        print(f"LOT6 HARNESS FAILED: {failures}")
        return 1
    print(
        "LOT6 HARNESS PASSED: "
        f"{clean_or_finding}/{clean_or_finding} independent/finding legs "
        f"passed and {controls}/{controls} planted controls/repairs "
        "flipped to nonzero."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
