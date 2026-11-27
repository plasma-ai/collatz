"""Explicit checks survive optimized Python and stop dependent work on failure."""
from tools import Checker

checker = Checker(quiet=True)


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise RuntimeError(label)
