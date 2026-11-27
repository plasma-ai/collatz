"""Explicit checks shared by this owner's exact arithmetic evidence."""
from tools import Checker

CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)
