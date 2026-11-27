"""Optimization-safe obligations shared by the local exact probes."""

from tools import Checker

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)
