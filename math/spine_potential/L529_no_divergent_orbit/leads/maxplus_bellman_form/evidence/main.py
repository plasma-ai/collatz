"""Driver: truncated max-plus Bellman recursion equals stopped-orbit maxima.

Exits 0 when every truncated Bellman value on [1, 20000] equals the
independently walked stopped-orbit maximum, the max-head mutation fails,
and the 5n+1 calibration exits its thresholds.
"""
import sys, runpy, os
sys.argv = ["probe.py", "--max-n", "20000", "--five-seed", "7",
            "--five-thresholds", "100,1000,10000,100000"]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
runpy.run_path("probe.py", run_name="__main__")
