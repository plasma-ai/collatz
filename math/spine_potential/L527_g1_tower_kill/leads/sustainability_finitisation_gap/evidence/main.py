"""Driver: the sustainability lead's two exact checks.

Runs the R-A pd-sparsity check (the record-ledger identity, the
depth-supply cap, and the assembled sparsity law on every maximal Q>V
stretch, V in {1, 2, 4, 8}, all odd seeds <= 20,000, coefficient
mutation control) and the independent SUST recomputation (the exact
Delta identity on seeds 1..199 and the exhaustive pd/clock-horizon
table for B = 1..16). Both are exact-arithmetic; expected runtime is
under ten seconds. Exits non-zero if either check fails.
"""
import os, runpy, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
for script in ("pd_sparsity_check.py", "indep_sust.py"):
    sys.argv = [script]
    try:
        runpy.run_path(script, run_name="__main__")
    except SystemExit as exc:
        if exc.code not in (0, None):
            sys.exit(exc.code)
print("SUSTAINABILITY-FINITISATION EVIDENCE: ALL CHECKS PASS")
