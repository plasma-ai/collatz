"""Optimization-safe obligations and disposable output location."""
from pathlib import Path
from tools import Checker
OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
CHECKER=Checker(quiet=True)
def require(ok,message):
    if not CHECKER.check(message,bool(ok)):
        raise ArithmeticError(message)
