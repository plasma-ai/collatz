"""Explicit evidence guards, including under optimized Python."""
from __future__ import annotations

from tools import Checker

checker = Checker(quiet=True)


def require(condition, message):
    if not checker.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
