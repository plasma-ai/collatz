"""Optimization-safe checks shared by the finite evidence legs."""

from tools import Checker

checks = Checker(quiet=True)


def require(condition, name):
    """Record every obligation and stop on the first failed prerequisite."""
    if not checks.check(name, bool(condition)):
        raise ArithmeticError(name)
