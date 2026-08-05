"""Evidence for the anchored cost's sign separation.

Runs the two-lane census at the pinned range (seeds to 4001, 48 steps):
on the plus lane every late deep (d >= 3) anchor has Z+ >= 1 with zero
identity or run failures; on the mirror lane zero-cost deep anchors
exist and every one carries 3^{O_a} = +1 mod 2^{d_a}; the group
certificate (-1 never in <3> mod 2^d, +1 always, 3 <= d <= 12) prints;
and the depth-3 parity mechanism is exceptionless in both directions.
Exit 0 = census verdict line printed.
"""

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

proc = subprocess.run(
    [sys.executable, str(HERE / "twin_separation.py"),
     "--max-seed", "4001", "--steps", "48",
     "--output", str(OUT / "twin_separation.json")],
    capture_output=True, text=True)
sys.stdout.write(proc.stdout)
sys.stderr.write(proc.stderr)
if proc.returncode != 0 or "TWIN_SEPARATION_OF_Z_FLOOR_CONFIRMED" not in proc.stdout:
    print("LEG FAILED")
    sys.exit(1)
print("ANCHORED_COST_SIGN_SEPARATION_PASS")
