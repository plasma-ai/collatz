"""Explicit author-evidence checks, active under optimized Python."""
from tools import Checker

CHECKER = Checker(quiet=True)


def need(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)
