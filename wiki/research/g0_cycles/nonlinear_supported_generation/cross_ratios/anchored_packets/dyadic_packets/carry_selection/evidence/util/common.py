"""Shared non-vacuous author checks."""
from tools import Checker

CHECK = Checker(quiet=True)


def require(ok, message):
    if not CHECK.check(message, bool(ok)):
        raise RuntimeError(message)
