"""Shared active checks; no success relies on Python assertions."""
from pathlib import Path
from tools import Checker

CHECKER = Checker(quiet=True)
EVIDENCE = Path(__file__).resolve().parents[1]
ASSETS = EVIDENCE / "assets"
ROOT = EVIDENCE.parents[4]


def need(condition, name):
    if not CHECKER.check(name, bool(condition)):
        raise RuntimeError(name)
