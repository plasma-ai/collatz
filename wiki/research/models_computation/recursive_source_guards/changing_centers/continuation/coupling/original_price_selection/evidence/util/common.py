"""Optimization-safe checks shared by the evidence modules."""

from tools import Checker

CHECKER = Checker(quiet=True)


def need(name, condition):
    if not CHECKER.check(name, bool(condition)):
        raise ValueError(name)
