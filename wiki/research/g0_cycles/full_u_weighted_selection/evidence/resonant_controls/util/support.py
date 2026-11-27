"""Optimization-safe obligations shared by the resonant selection checks."""

from tools import Checker

CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)
