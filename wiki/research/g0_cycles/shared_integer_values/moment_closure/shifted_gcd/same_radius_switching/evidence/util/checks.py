"""Explicit failure guards shared by the exact arithmetic checks."""
from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
