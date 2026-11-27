"""Obligations that remain active under optimized Python."""

from tools import Checker

CHECKER = Checker(quiet=True)


def ck(value, label):
    if not CHECKER.check(label, bool(value)):
        raise ArithmeticError(label)
