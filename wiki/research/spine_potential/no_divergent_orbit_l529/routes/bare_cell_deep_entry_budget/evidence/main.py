"""Driver: excursion identity, corrected core, and boundary calibration.

Runs the exact-integer probe at reduced bounds; exits 0 on zero failures of
the corrected core (N = O - O^{t>=2}, e >= O+N-2, drop identity) and on the
recorded literal-identity counterexample being reproduced.
"""
import sys, runpy, os
sys.argv = ["probe.py", "--max-start", "20000", "--max-c-steps", "128"]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
runpy.run_path("probe.py", run_name="__main__")
