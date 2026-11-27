"""Checks shared by the entry point and its local helpers."""

from __future__ import annotations

from tools import Checker

CHECK = Checker(quiet=True)


def require(condition: bool, name: str) -> None:
    """Record the condition and stop immediately on failure."""
    if not CHECK.check(name, condition):
        raise RuntimeError(name)
