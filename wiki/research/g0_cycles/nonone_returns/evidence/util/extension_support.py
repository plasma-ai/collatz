"""Shared, optimization-immune checks for the retained return constructions."""

from __future__ import annotations

from tools import Checker

CHECK = Checker(quiet=True)


def require(condition, description='exact arithmetic obligation'):
    """Record every obligation and stop before using a failed premise."""
    if not CHECK.check(description, bool(condition)):
        raise ArithmeticError(description)
