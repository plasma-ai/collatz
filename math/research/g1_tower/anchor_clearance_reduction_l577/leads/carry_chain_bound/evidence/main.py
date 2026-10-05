"""Driver: the carry-chain bound's independent audit at its default.

Runs carry_chain_audit.py over all odd seeds <= 100,000 (exact integer
arithmetic in every verdict; expected runtime under ten seconds): the
L577(C) recursion cross-check, CP2 at s = 1 in exact form, and the
repaired display with both final bounds on every maximal carried chain,
plus the two mutation controls that must fire. Exits non-zero on any
failure.
"""
import os, runpy, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.argv = ["carry_chain_audit.py"]
try:
    runpy.run_path("carry_chain_audit.py", run_name="__main__")
except SystemExit as exc:
    if exc.code not in (0, None):
        sys.exit(exc.code)
print("CARRY-CHAIN BOUND EVIDENCE: ALL CHECKS PASS")
