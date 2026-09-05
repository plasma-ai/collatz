#!/usr/bin/env python3
"""Run every independent leg and its required failing-input control."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


LEGS = (
    "leg_dictionary.py",
    "leg_fiber_interval.py",
    "leg_translate_criterion.py",
    "leg_chaining.py",
    "leg_carry_defect.py",
    "leg_impossibility.py",
    "leg_tif_witness.py",
    "leg_evidence_coverage.py",
)


def main() -> int:
    root = Path(__file__).resolve().parent
    for leg in LEGS:
        path = root / leg
        normal = subprocess.run(
            [sys.executable, str(path)],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=300,
            check=False,
        )
        print(f"=== {leg} ===")
        print(normal.stdout, end="")
        if normal.returncode:
            print(f"FAIL: {leg} normal exit {normal.returncode}")
            return 1

        mutation = subprocess.run(
            [sys.executable, str(path), "--negative-control"],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=300,
            check=False,
        )
        if mutation.returncode == 0:
            print(f"FAIL: {leg} negative control survived")
            return 1
        print(
            f"MUTATION KILLED: {leg} --negative-control "
            f"(exit {mutation.returncode})"
        )
    print(f"ALL {len(LEGS)} INDEPENDENT LEGS PASS; ALL MUTATIONS KILLED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
