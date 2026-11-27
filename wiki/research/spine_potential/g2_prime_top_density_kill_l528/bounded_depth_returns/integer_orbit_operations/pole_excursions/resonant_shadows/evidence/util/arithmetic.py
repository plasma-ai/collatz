"""Shared exact-check harness and owned output path."""

from pathlib import Path
from tools import Checker

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "output"
ASSETS = HERE / "assets"
CHECKER = Checker(quiet=True)


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise RuntimeError(label)
