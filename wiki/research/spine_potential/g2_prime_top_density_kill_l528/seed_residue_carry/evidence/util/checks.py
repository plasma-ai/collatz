"""Optimization-safe obligations for the finite carry evidence."""

from tools import Checker

checker = Checker(quiet=True)


def require(condition, name):
    """Record a check and stop before using a failed premise."""
    if not checker.check(name, bool(condition)):
        raise ValueError(name)
