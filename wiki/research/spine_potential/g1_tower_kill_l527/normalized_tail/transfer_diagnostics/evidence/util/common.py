"""Optimization-safe finite mathematical obligations."""

from __future__ import annotations

from tools import Checker

CHECKER = Checker(quiet=True)


def verify(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
