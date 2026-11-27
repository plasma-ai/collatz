"""Optimization-safe obligations for the declared exact finite domains."""
from tools import Checker

checker = Checker(quiet=True)


def require(condition, name):
    if not checker.check(name, bool(condition)):
        raise ValueError(name)
