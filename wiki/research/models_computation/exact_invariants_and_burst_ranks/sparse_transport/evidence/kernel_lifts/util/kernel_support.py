"""Shared exact checks for contact-kernel evidence."""
from pathlib import Path
from tools import Checker

HERE=Path(__file__).resolve().parents[1]
OUT=HERE/'output'
CHECKER=Checker(quiet=True)

def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)
