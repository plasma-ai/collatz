"""Driver: the joint-family indexing identity at power-of-three conductors.

Exits 0 on zero joint-family/sign-shift/carry-duality/window-minimum
failures at conductors 3^n, 2 <= n <= 7, with both mutations firing.
"""
import sys, runpy, os
sys.argv = ["probe.py", "--min-conductor-exponent", "2",
            "--max-conductor-exponent", "7", "--max-window-length", "32"]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
runpy.run_path("probe.py", run_name="__main__")
