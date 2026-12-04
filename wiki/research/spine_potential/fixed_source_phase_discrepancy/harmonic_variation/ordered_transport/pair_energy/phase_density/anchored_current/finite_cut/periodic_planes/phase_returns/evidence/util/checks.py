"""Explicit checks remain active under Python optimization."""

from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, condition):
        raise ValueError(label)
