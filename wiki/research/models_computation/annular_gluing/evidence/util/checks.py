"""Optimization-immune exact checks shared by the annular evidence."""

from tools import Checker

checker = Checker(quiet=True)


def require(condition, name):
    if not checker.check(name, bool(condition)):
        raise ArithmeticError(name)
