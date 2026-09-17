#!/usr/bin/env python3
"""Run all real M21-X legs and require every planted control to flip."""

from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys


def run(command: list[str], expected_zero: bool, label: str) -> bool:
    print(f"\n=== {label} ===")
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    print(result.stdout, end="")
    print(
        f"observed_exit={result.returncode}, "
        f"expected={'0' if expected_zero else 'nonzero'}"
    )
    if expected_zero:
        return result.returncode == 0 and "REAL LEG PASS" in result.stdout
    return result.returncode != 0 and "CONTROL FLIPPED" in result.stdout


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()
    repo = pathlib.Path(args.repo_root).resolve()
    here = pathlib.Path(__file__).resolve().parent
    py = sys.executable
    outcomes: list[bool] = []

    pairs = [
        ("leg1_direct_necklace.py", "--control-admit-invalid"),
        ("leg2_coalescence.py", "--control-bad-exponent"),
        ("leg3_wrap_transport.py", "--control-bad-sign"),
        ("leg4_frame_arithmetic.py", "--control-bad-constant"),
    ]
    for index, (name, control) in enumerate(pairs, start=1):
        base = [py, str(here / name)]
        outcomes.append(run(base, True, f"leg{index} real"))
        outcomes.append(run(base + [control], False, f"leg{index} control"))

    author = [
        py,
        str(here / "leg5_author_battery.py"),
        "--repo-root",
        str(repo),
    ]
    outcomes.append(run(author, True, "leg5 real"))
    outcomes.append(
        run(
            author + ["--control-expected-count"],
            False,
            "leg5 control",
        )
    )

    gate = [
        py,
        str(here / "leg6_per_site_gate_attack.py"),
        "--repo-root",
        str(repo),
    ]
    outcomes.append(run(gate, True, "leg6 real attack"))
    outcomes.append(
        run(
            gate + ["--control-repaired-gate"],
            False,
            "leg6 control",
        )
    )

    if all(outcomes):
        print("\nM21-X COMPLETE HARNESS: 6 REAL LEGS PASS; 6 CONTROLS FLIPPED")
        return 0
    print(f"\nM21-X COMPLETE HARNESS FAILED: outcomes={outcomes}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

