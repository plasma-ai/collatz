"""Optimization-immune validation and disposable output location."""
from pathlib import Path
from tools import Checker

CHECKER = Checker(quiet=True)
OUTPUT = Path(__file__).resolve().parents[1] / 'output'

def require(condition, label):
    """Record every invariant and stop before a failed premise is used."""
    if not CHECKER.check(label, bool(condition)):
        CHECKER.finish()
        raise ValueError(label)
