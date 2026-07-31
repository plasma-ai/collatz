#!/usr/bin/env python3
"""Run lot-3 exact/finding legs and require every control to flip."""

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
        ("Frame mathematics", "frame_exact.py", [], 0),
        (
            "j8 off-by-one threshold control",
            "frame_exact.py",
            ["--control", "j8_A_63"],
            1,
        ),
        (
            "horizon off-by-one threshold control",
            "frame_exact.py",
            ["--control", "horizon_A_682"],
            1,
        ),
        (
            "valuation false-cap control",
            "frame_exact.py",
            ["--control", "valuation_cap_p8"],
            1,
        ),
        (
            "Lemma R false-slope control",
            "frame_exact.py",
            ["--control", "lemma_R_slope_plus_one"],
            1,
        ),
        (
            "Commissioned-checker attribution finding",
            "checker_attribution.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Checker-attribution planted repair",
            "checker_attribution.py",
            ["--frozen-root", frozen, "--control", "repaired"],
            1,
        ),
        (
            "Horizon exact-data table-label finding",
            "table_label.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "Horizon table-label planted repair",
            "table_label.py",
            ["--frozen-root", frozen, "--control", "floor_headers"],
            1,
        ),
        (
            "j8 dossier-threshold mutation finding",
            "dossier_mutation.py",
            ["--frozen-root", frozen],
            0,
        ),
        (
            "j8 genuinely gated census control",
            "dossier_mutation.py",
            ["--frozen-root", frozen, "--control", "covered_census"],
            1,
        ),
    ]
    failures: list[str] = []
    for label, script, case_args, expected_class in cases:
        command = [sys.executable, str(HERE / script), *case_args]
        display = [
            str(NODE_REL / "tmp/venv/bin/python"),
            str(NODE_REL / "harness/lot3" / script),
            *[
                str(NODE_REL / "tmp/frozen")
                if item == frozen
                else item
                for item in case_args
            ],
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
        if not ok:
            failures.append(label)
    print("=" * 78)
    if failures:
        print(f"LOT3 HARNESS FAILED: {failures}")
        return 1
    print(
        "LOT3 HARNESS PASSED: 4/4 clean/finding legs passed and "
        "7/7 planted controls/repairs flipped to nonzero."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
