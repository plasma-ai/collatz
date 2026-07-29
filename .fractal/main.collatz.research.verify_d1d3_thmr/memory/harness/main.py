#!/usr/bin/env python3
"""Run both independent verification lots with their commissioned bounds."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
COMMANDS = [
    [
        sys.executable,
        str(HERE / "frozen_surface_audit.py"),
    ],
    [
        sys.executable,
        str(HERE / "lot1_integer_orbits.py"),
        "--bound",
        "1000000",
        "--max-steps",
        "20000",
        "--germ-samples",
        "2000",
        "--path-length",
        "100",
    ],
    [
        sys.executable,
        str(HERE / "lot2_independent.py"),
        "--smt-timeout-ms",
        "30000",
        "--dps",
        "100",
        "--resolvent-terms",
        "40",
    ],
]


def main() -> int:
    labels = ("frozen surfaces", "independent lot 1", "independent lot 2")
    for label, command in zip(labels, COMMANDS, strict=True):
        print(f"=== {label} ===", flush=True)
        completed = subprocess.run(command, check=False)
        if completed.returncode:
            print(f"{label.upper()} FAILED with exit {completed.returncode}")
            return completed.returncode
    print("ALL INDEPENDENT LOTS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
