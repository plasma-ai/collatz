"""Recompute the same complete budget for the fixed EOE input."""
from pathlib import Path
import runpy,sys
sys.argv=["reserve_crossing.py","010"]
runpy.run_path(str(Path(__file__).with_name("reserve_crossing.py")),run_name="__main__")
