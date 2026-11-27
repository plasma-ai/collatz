"""Optimization-safe exact obligations for this finite evidence suite."""
from pathlib import Path
from tools import Checker
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
checker=Checker(quiet=True)
checks_performed=0

def require(ok, label):
    global checks_performed
    checks_performed+=1
    if not checker.check(label, bool(ok)):
        raise ArithmeticError(label)
