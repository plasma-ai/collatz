"""Shared explicit checks and disposable output for full-source block values."""
from pathlib import Path
from tools import Checker

CHECKER = Checker(quiet=True)
OUTPUT = Path(__file__).resolve().parents[1] / 'output'
OUTPUT.mkdir(exist_ok=True)


def check(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise RuntimeError(message)
