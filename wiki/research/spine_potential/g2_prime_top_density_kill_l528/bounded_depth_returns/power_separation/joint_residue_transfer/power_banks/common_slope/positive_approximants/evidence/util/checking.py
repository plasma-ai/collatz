"""Obligations remain active under optimized Python."""

from __future__ import annotations

from tools import Checker

checks = Checker(quiet=True)


def require(test, label):
    checks.check(label, bool(test))
    if not test:
        raise RuntimeError(label)
