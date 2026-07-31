#!/usr/bin/env python3
"""Planted negative controls for every independent lot-2 checking family."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def expect_failure(name: str, command: list[str]) -> None:
    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=90,
        check=False,
    )
    if result.returncode == 0:
        raise AssertionError(f"CONTROL MISSED {name}\n{result.stdout}")
    last = result.stdout.strip().splitlines()[-1] if result.stdout.strip() else "(no output)"
    print(f"CONTROL FIRED {name} rc={result.returncode} last={last}")


def main() -> None:
    here = Path(__file__).resolve().parent
    py = sys.executable
    controls = (
        (
            "Lemma A exponent mutation",
            [py, str(here / "lemma_a_attack.py"), "--max-m", "3", "--mutate-formula"],
        ),
        ("IFS map constant mutation", [py, str(here / "ifs_exact.py"), "--mutate-map"]),
        (
            "IFS interval endpoint mutation",
            [py, str(here / "ifs_exact.py"), "--mutate-endpoint"],
        ),
        (
            "finite-net error bound mutation",
            [py, str(here / "ifs_exact.py"), "--mutate-net-bound"],
        ),
        (
            "Lemma C one-cell cap mutation",
            [py, str(here / "certificate_floor.py"), "--cell-cap", "1"],
        ),
        (
            "Lemma C stronger floor mutation",
            [py, str(here / "certificate_floor.py"), "--mutate-floor"],
        ),
        (
            "membership strict-growth predicate mutation",
            [py, str(here / "membership_rotations.py"), "--max-knobs", "3", "--mutate-predicate"],
        ),
        (
            "P(16) quoted census mutation",
            [py, str(here / "horn_direction.py"), "--max-n", "20", "--mutate-expected"],
        ),
    )
    for name, command in controls:
        expect_failure(name, command)
    print(f"CONTROL SUMMARY {len(controls)}/{len(controls)} verifier controls fired")


if __name__ == "__main__":
    main()
