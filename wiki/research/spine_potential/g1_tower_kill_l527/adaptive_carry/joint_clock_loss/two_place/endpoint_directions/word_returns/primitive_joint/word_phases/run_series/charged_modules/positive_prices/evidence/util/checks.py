"""Optimization-immune checks and declared mathematical helper imports."""
from pathlib import Path
import sys
from tools import Checker
HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
OUT = HERE.parent/'output'
ASSETS = HERE.parent/'assets'
OUT.mkdir(exist_ok=True)
sys.path.append(str(HERE.parents[2]/'evidence'/'util'))
sys.path.append(str(HERE.parents[3]/'evidence'/'util'))
checker = Checker(quiet=True)
def require(condition, description):
    if not checker.check(description, bool(condition)):
        raise ValueError(description)
