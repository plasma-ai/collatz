#!/usr/bin/env python3
"""Run all real L619 legs and require every planted control to flip."""

from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys


def run(command: list[str], expected: int, label: str) -> bool:
    print(f"\n=== {label} ===")
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=180,
    )
    print(result.stdout, end="")
    print(f"observed_exit={result.returncode}, expected_exit={expected}")
    if expected == 0:
        return result.returncode == 0 and "REAL LEG PASS" in result.stdout
    return result.returncode != 0 and "CONTROL FLIPPED" in result.stdout


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True)
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()

    here = pathlib.Path(__file__).resolve().parent
    python = sys.executable
    outcomes: list[bool] = []

    for number in range(1, 5):
        suffix = {
            1: "mechanism.py",
            2: "swap_rmin.py",
            3: "caps_chain.py",
            4: "closure_exclusion.py",
        }[number]
        script = here / f"leg{number}_{suffix}"
        base = [python, str(script)]
        outcomes.append(run(base, 0, f"leg{number} real"))
        outcomes.append(run(base + ["--control"], 1, f"leg{number} control"))

    author_script = here / "leg5_author_run.py"
    author_out = pathlib.Path(args.out_dir).resolve() / "author_real"
    author_base = [
        python,
        str(author_script),
        "--repo-root",
        str(pathlib.Path(args.repo_root).resolve()),
        "--out-dir",
        str(author_out),
    ]
    outcomes.append(run(author_base, 0, "leg5 real"))
    outcomes.append(
        run(
            author_base[:-1]
            + [str(pathlib.Path(args.out_dir).resolve() / "author_control")]
            + ["--control"],
            1,
            "leg5 control",
        )
    )

    if all(outcomes):
        print("\nL619 COMPLETE HARNESS: 5 REAL LEGS PASS; 5 CONTROLS FLIPPED")
        return 0
    print("\nL619 COMPLETE HARNESS FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
