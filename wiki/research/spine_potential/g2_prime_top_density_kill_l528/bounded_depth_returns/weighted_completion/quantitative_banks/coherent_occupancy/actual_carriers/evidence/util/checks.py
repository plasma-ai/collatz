"""Optimization-immune checks for exact carrier evidence."""
from tools import Checker

CHECK = Checker(quiet=True)


def need(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)
