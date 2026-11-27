"""Checks remain active when the interpreter runs with optimization."""

from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
