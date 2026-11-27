"""Explicit mathematical guards, active under optimized Python too."""

from __future__ import annotations

from tools import Checker

checker = Checker(quiet=True)


def require(condition, message):
    if not checker.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
