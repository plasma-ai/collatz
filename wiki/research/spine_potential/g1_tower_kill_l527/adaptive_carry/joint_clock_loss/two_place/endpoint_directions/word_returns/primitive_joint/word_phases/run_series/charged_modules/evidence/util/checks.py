"""Optimization-immune guards and declared corpus helper dependencies."""
from pathlib import Path
import sys
from tools import Checker

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
# Reuse the run-series exact determinant, interpolation and Newton helpers.
PARENT_UTIL = HERE.parents[2] / "evidence" / "util"
sys.path.append(str(PARENT_UTIL))
checker = Checker(quiet=True)

def require(condition, description):
    if not checker.check(description, bool(condition)):
        raise ValueError(description)
