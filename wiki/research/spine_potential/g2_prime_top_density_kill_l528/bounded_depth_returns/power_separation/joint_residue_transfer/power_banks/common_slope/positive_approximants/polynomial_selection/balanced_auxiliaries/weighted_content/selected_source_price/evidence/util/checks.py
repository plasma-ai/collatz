"""Theorem checks remain active with python -O."""

from tools import Checker

CHECKER = Checker(quiet=True)


def require(name, condition):
    if not CHECKER.check(name, bool(condition)):
        raise ValueError(name)
