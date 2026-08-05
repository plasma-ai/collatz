"""Evidence for the diagonal-exposure wall.

Two legs. (1) The exposure/Z-floor battery (the repaired
constant-memory form: -1 not in <3> mod 2^d certified by reduction
mod 8, never by subgroup enumeration): exposure-inertness at every
late anchor and depth, the Z-floor at deep anchors, and the BW-EXPOSE
late-window sweep with zero positive diagonal charges. (2) The pinch
scope check: the exact shallow late cells refuting the UNQUALIFIED
simultaneous-positivity sentence (the pinch holds only at depth >= 3;
the wall's brick, Statement A, is untouched — both witnesses carry
zero diagonal charge and so witness FOR the wall). Exit 0 = both
verdict lines printed.
"""

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

battery = subprocess.run(
    [sys.executable, str(HERE / "exposure_zfloor_battery.py"),
     "--max-seed", "250", "--steps", "40",
     "--output", str(OUT / "battery.json")],
    capture_output=True, text=True)
sys.stdout.write(battery.stdout)
sys.stderr.write(battery.stderr)
if (battery.returncode != 0
        or "ALL EXPECTED OUTCOMES MET" not in battery.stdout):
    print("BATTERY LEG FAILED")
    sys.exit(1)

scope = subprocess.run(
    [sys.executable, str(HERE / "pinch_scope_check.py"),
     "--output", str(OUT / "pinch_scope.json")],
    capture_output=True, text=True)
sys.stdout.write(scope.stdout)
sys.stderr.write(scope.stderr)
if (scope.returncode != 0
        or "UNQUALIFIED_PINCH_C_POSITIVITY_REFUTED" not in scope.stdout):
    print("SCOPE LEG FAILED")
    sys.exit(1)
print("DIAGONAL_EXPOSURE_WALL_PASS")
