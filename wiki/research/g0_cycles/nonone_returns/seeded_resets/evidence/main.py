"""Replay exact reset classifications, symbolic stages and ordinary controls.

Run from the repository root with uv run --no-sync python -O on this file.
The default checks all stated symbolic and ordinary sample domains; --extended
also replays the complete face-radius census through debt ten and the finite
3z-17 shadow survey. Exact integer and rational arithmetic only. No universal
seeded bound is inferred from the finite checks. Products go to output/.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
COMMON = HERE.parents[1] / "evidence"
GROUPS = {
    "controls": ("controls",),
    "calculus": ("exact_checks", "reset_gates", "suffix_budget", "seed_ledger"),
    "classification": ("initial_classes", "crossing_resets"),
    "families": (
        "internal_family",
        "cylinder_checks",
        "cylinders",
        "initial_classes",
        "crossing_resets",
    ),
    "shadows": ("ordinary_shadows",),
    "interfaces": ("first_one",),
    "stages": ("debt_six", "odd_stage"),
    "windows": ("division_window", "suffix_budget"),
    "progressions": ("parameter_progressions", "ordinary_paid_lifts"),
    "normalized": ("normalized_interface", "adaptive_residual"),
    "shadow_limits": ("shadow_limits", "periodic_budget", "small_entry"),
    "paid": (
        "division_window", "suffix_budget", "parameter_progressions",
        "ordinary_paid_lifts", "normalized_interface", "adaptive_residual",
        "shadow_limits", "periodic_budget", "small_entry", "controls",
    ),
}


def main() -> int:
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--select", choices=tuple(GROUPS))
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()
    check = Checker(quiet=True)
    selected = (args.select,) if args.select else tuple(GROUPS)
    scripts = list(dict.fromkeys(name for group in selected for name in GROUPS[group]))
    if args.extended:
        scripts += ["face_radius", "shadow_seventeen", "family_graph", "large_entry"]
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    for name in scripts:
        print(f"Running {name}", flush=True)
        result = subprocess.run(
            [sys.executable, "-O", str(HERE / "util" / f"{name}.py"), str(COMMON)],
            text=True,
            capture_output=True,
            check=False,
        )
        (output / f"{name}.log").write_text(result.stdout + result.stderr)
        check.check(name, result.returncode == 0, result.stderr[-3000:])
        if result.returncode:
            print(result.stdout[-3000:] + result.stderr[-3000:], flush=True)
            return check.finish()
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
