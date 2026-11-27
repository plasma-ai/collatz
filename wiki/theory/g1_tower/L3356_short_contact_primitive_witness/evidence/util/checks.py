"""Explicit mathematical checks, including under python -O."""

from tools import Checker

CHECKER = Checker(quiet=True)


def check(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise RuntimeError(message)
