"""Optimization-independent mathematical checks."""

from tools import Checker

CHECKER = Checker(quiet=True)


def check(condition, label):
    if not CHECKER.check(label, condition):
        raise ValueError(label)
