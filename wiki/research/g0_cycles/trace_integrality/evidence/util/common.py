"""Explicit mathematical checks, including under optimized Python."""

from __future__ import annotations

from tools import Checker

CHECKER = Checker(quiet=True)


def need(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise RuntimeError(message)
