"""Driver: the tape-infinitude form's three exact checks.

Runs the affine cylinder-lift check (each template lift verified to
realize its word by iterating T; bit tallies of the residues R_N), the
divergence-positionality identity check (x_N = P_N(n + S_N) exact at
120 prefixes for nine seeds; DIV* separating divergent-shaped templates
from real orbits), and the H1-forces-divergence sanity face (the
depth-size bound 2^d | x+1 => x >= 2^d - 1, pd recurrence exhibited on
real orbits, and the contrapositive shape on bounded orbits). Exits
non-zero on any assertion or check failure.
"""
import os, runpy, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
for script in (
    "tape_infinitude.py",
    "divergence_is_positional.py",
    "h1_implies_div_check.py",
):
    sys.argv = [script]
    try:
        runpy.run_path(script, run_name="__main__")
    except SystemExit as exc:
        if exc.code not in (0, None):
            sys.exit(exc.code)
print("TAPE-INFINITUDE EVIDENCE: ALL CHECKS PASS")
