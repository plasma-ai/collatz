"""Shared explicit obligations, active with optimized Python."""
from tools import Checker

CHECKER = Checker(quiet=True)


def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise AssertionError(label)
