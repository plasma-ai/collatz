"""Checks remain active under python -O."""

from tools import Checker

CHECK = Checker(quiet=True)


def require(condition, name):
    if not CHECK.check(name, bool(condition)):
        raise ArithmeticError(name)
