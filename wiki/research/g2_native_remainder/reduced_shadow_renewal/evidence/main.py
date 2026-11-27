"""Exact reduced-shadow, restart, and bounded-recoding controls.

From the repository root:
uv run --no-sync python wiki/research/g2_native_remainder/reduced_shadow_renewal/evidence/main.py

Default and --quick run the same deterministic integer/Fraction checks:
512 nine-symbol source cylinders and 28,672 literal updates; unchanged
sharp cancellation and direct-clock fixtures; 7,035 reset splits on each
of five ordinary outputs; the retained 61-symbol restart witness; finite
half-floor and recoding-phase controls; complete bounded-history scale
grids stated on the owning page. Expected runtime: under two minutes,
under 4 GiB. Required input is assets/restart_code.txt; no discovery log
or private file is read. Disposable details go to ignored output/.

Finite tests do not prove an infinite ordinary source, an all-depth
recoding classification, or a cumulative renewal bound. The analytic
proofs supply the all-depth and all-length deductions.
"""

import json
from pathlib import Path

from util import coupling, recodings, windows

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checks, data = Checker(), {}
    groups = (
        ("fully reduced literal cylinders", coupling.literal_cylinders),
        ("unchanged sharp shadows and direct clocks", coupling.sharp_states),
        ("forcing and full reset prices", coupling.forcing_and_resets),
        ("ordinary all-length restart obstruction", windows.restart),
        ("conditional half-floor repair", windows.half_floor),
        (
            "known recoding count cones and phase prices",
            windows.recoded_windows_and_phases,
        ),
        ("bounded-history self-recoding grids", recodings.self_recoding_games),
        ("all-five-one recoding grids", recodings.five_one_games),
        (
            "constant-slope barrier and ordinary late switches",
            recodings.designated_slope_barrier,
        ),
    )
    for name, run in groups:
        try:
            data[name] = run()
        except (ArithmeticError, LookupError, OSError, TypeError, ValueError) as error:
            checks.check(name, False, f"{type(error).__name__}: {error}")
        else:
            checks.check(name, True)
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "details.json").write_text(json.dumps(data, indent=2, default=str) + "\n")
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
