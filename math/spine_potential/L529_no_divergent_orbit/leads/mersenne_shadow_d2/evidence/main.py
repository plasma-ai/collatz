"""Driver: the 2^(3r+1) Mersenne-shadow dictionary and exit law.

Exhaustive exact check over all positive odd x below 2^20; exits 0 on zero
dictionary/exit-law failures with both neighbouring constants refuted.
"""
import sys, runpy, os
sys.argv = ["probe.py", "--max-x-exclusive", str(2**20)]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
runpy.run_path("probe.py", run_name="__main__")
