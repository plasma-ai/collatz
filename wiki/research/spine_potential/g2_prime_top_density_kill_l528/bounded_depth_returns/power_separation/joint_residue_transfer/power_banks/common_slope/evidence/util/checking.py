"""Exact mathematical obligations remain active under python -O."""

from __future__ import annotations

from tools import Checker

checks = Checker(quiet=True)


def need(ok, label):
    if not checks.check(label, bool(ok)):
        raise ValueError(label)
