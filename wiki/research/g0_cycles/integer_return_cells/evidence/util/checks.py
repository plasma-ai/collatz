"""Optimization-safe mathematical checks shared by the retained replay."""

from __future__ import annotations

from tools import Checker

CHECK = Checker(quiet=True)


def require(condition, name):
    """Record an obligation and stop on its first failure."""
    if not CHECK.check(name, bool(condition)):
        raise RuntimeError(name)
