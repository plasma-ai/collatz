"""Corroborating leg for the PF-H2-minus residual page.

Runs the clock-identity + ghost-law harness with pinned arguments and
requires its printed verdict line. The harness checks, on finite prefixes
of convergent fixtures (15 cells: five seeds, three tail bases, widths
0-6): (I1) O(N) two ways, (I2) the door tame set equals L325(e)'s W-tame
set elementwise as cleared-integer inequalities, (I3) A = R at odd points
with the Syracuse e_p cross-representation, (I4) the tame-value bound,
and (G) the L34 ghost's last-tame-time law floor(W/(log2(3)-1)) at widths
0-8 by exact boundary comparison. It proves nothing about divergent
orbits (its header says so); the page's equivalence retains L683 at tier 0 and L325(e) at tier 1.
Also runs the carry-balance, nonlocal-completion and complete-diagram
controls. No leg
proves the open payment inequality. Exit 0 requires all legs.
"""

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

proc = subprocess.run(
    [sys.executable, str(HERE / "q2_clock_ghost.py"), "--horizon", "600",
     "--output", str(OUT / "q2_branch.json")],
    capture_output=True, text=True)
sys.stdout.write(proc.stdout)
sys.stderr.write(proc.stderr)
if proc.returncode != 0 or "Q2_BRANCH_CLOCK_IDENTITY_PASS" not in proc.stdout:
    print("LEG FAILED")
    sys.exit(1)
code = subprocess.call([sys.executable, str(HERE / "carry_balance" / "main.py")])
if code != 0:
    sys.exit(code)
code = subprocess.call([sys.executable, str(HERE / "nonlocal_completion.py")])
if code != 0:
    sys.exit(code)
code = subprocess.call([sys.executable, str(HERE / "diagram_reductions.py")])
if code != 0:
    sys.exit(code)
print("PF_H2_MINUS_CORROBORATION_PASS")
