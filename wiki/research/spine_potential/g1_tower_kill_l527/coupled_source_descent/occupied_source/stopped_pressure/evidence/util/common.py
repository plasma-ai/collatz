"""Shared optimized-Python-safe failure reporting."""

from tools import Checker

CHECKER = Checker(quiet=True)


def need(value, message):
    if not CHECKER.check(message, bool(value)):
        raise RuntimeError(message)
