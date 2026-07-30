"""Driver: the tape-infinitude form's two exact checks.

Runs the affine cylinder-lift check (each template lift verified to
realize its word by iterating T; bit tallies of the residues R_N) and
the divergence-positionality identity check (x_N = P_N(n + S_N) exact at
120 prefixes for nine seeds; DIV* separating divergent-shaped templates
from real orbits). Exits non-zero on any assertion failure.
"""
import os, runpy, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
for script in ("tape_infinitude.py", "divergence_is_positional.py"):
    sys.argv = [script]
    runpy.run_path(script, run_name="__main__")
print("TAPE-INFINITUDE EVIDENCE: ALL CHECKS PASS")
