"""Exact guards stay active under optimization."""
from pathlib import Path
from tools import Checker
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(parents=True,exist_ok=True)
checker=Checker(quiet=True)
checks_performed=0
def require(condition, detail):
    global checks_performed
    checks_performed+=1
    if not checker.check(str(detail), bool(condition)):
        raise ValueError(str(detail))
