#!/usr/bin/env python3
"""Run planted controls; every independent leg has a failing input."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--scratch", required=True, type=Path)
    args = ap.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=False)
    here = Path(__file__).resolve().parent
    py = sys.executable
    cases = [
        (
            "restatement_wrong_standing",
            [py, str(here / "restatement_fidelity.py"), "--root", str(args.root),
             "--control", "wrong_standing"],
        ),
        (
            "restatement_missing_sign",
            [py, str(here / "restatement_fidelity.py"), "--root", str(args.root),
             "--control", "missing_sign_fence"],
        ),
        (
            "reframing_wrong_G",
            [py, str(here / "reframing.py"), "--control", "wrong_g_exponent"],
        ),
        (
            "reframing_wrong_K",
            [py, str(here / "reframing.py"), "--control", "wrong_k_bracket"],
        ),
        (
            "reframing_inactive_anchor",
            [py, str(here / "reframing.py"), "--control", "sharp_inactive"],
        ),
        (
            "norm_bad_certificate",
            [py, str(here / "norm_crossover.py"), "--control", "certificate_6_8"],
        ),
        (
            "norm_reverse_sigma",
            [py, str(here / "norm_crossover.py"), "--control", "reverse_sigma"],
        ),
        (
            "norm_density_decides",
            [py, str(here / "norm_crossover.py"), "--control", "density_decides_order"],
        ),
        (
            "secondary_wrong_T1",
            [py, str(here / "secondary.py"), "--control", "wrong_T1"],
        ),
        (
            "secondary_wrong_CP",
            [py, str(here / "secondary.py"), "--control", "wrong_cp_count"],
        ),
        (
            "secondary_hide_position_witness",
            [py, str(here / "secondary.py"), "--control", "erase_position_counterexample"],
        ),
        (
            "engine_screen_inventory",
            [
                py,
                str(here / "engine_screening.py"),
                "--root",
                str(args.root),
                "--scratch",
                str(args.scratch / "screen"),
                "--summary",
                str(args.scratch / "screen_summary.json"),
                "--control-missing-case",
            ],
        ),
        (
            "dependency_stale",
            [py, str(here / "dependency_inventory.py"), "--control-stale"],
        ),
    ]
    fired = 0
    for name, command in cases:
        result = subprocess.run(
            command,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
            timeout=1200,
        )
        (args.scratch / f"{name}.out").write_text(result.stdout)
        if result.returncode == 0:
            raise AssertionError(f"control did not fire: {name}")
        fired += 1
        last = result.stdout.strip().splitlines()[-1] if result.stdout.strip() else "<empty>"
        print(f"CONTROL FIRED name={name} rc={result.returncode} last={last}")
    if fired != 13:
        raise AssertionError(f"control count is {fired}, not 13")
    print(f"CONTROLS PASS fired={fired} legs_covered=6")


if __name__ == "__main__":
    main()
