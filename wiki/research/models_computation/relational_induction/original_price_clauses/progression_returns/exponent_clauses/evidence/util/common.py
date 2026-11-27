"""Fail-closed author checks, including under optimized Python."""

from tools import Checker

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)
