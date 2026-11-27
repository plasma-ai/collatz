"""Failure checks used inside the exact constructions, including under -O."""

from __future__ import annotations

from tools import Checker

CHECKS = Checker(quiet=True)


def require(condition, detail):
    if not CHECKS.check(detail, bool(condition)):
        raise ValueError(detail)
