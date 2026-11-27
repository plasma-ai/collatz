"""Checks remain active under optimized Python."""

from __future__ import annotations

from tools import Checker

CHECKER = Checker(quiet=True)


def require(name, condition):
    """Record an exact obligation and fail immediately if it is false."""
    if not CHECKER.check(name, condition):
        raise ArithmeticError(name)
