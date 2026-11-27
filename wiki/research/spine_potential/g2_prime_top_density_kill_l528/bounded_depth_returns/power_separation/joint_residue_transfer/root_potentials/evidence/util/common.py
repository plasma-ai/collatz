"""Optimization-safe guards shared by the exact evidence legs."""
from tools import Checker

checks = Checker(quiet=True)


def require(ok, name):
    if not checks.check(name, bool(ok)):
        raise ValueError(name)
