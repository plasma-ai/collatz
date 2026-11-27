"""Exact obligations remain active under python -O."""

from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
