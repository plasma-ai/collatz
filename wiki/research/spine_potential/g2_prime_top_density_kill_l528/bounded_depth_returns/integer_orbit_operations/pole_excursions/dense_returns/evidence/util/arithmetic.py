"""Shared optimization-safe checks and owned output paths."""
from pathlib import Path
from tools import Checker
HERE = Path(__file__).resolve().parents[1]
ASSETS = HERE / 'assets'
OUT = HERE / 'output'
CHECKER = Checker(quiet=True)
def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)
