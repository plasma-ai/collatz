"""Explicit checks and ignored products for causal source selection."""

from pathlib import Path
from tools import Checker

CHECKER = Checker(quiet=True)
OUTPUT = Path(__file__).resolve().parents[1] / 'output'
OUTPUT.mkdir(exist_ok=True)


def check(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise RuntimeError(label)
