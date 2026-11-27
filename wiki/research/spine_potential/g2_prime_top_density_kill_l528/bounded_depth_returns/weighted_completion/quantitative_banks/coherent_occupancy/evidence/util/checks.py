"""Shared optimization-immune checks for the retained exact evidence."""
from __future__ import annotations

from tools import Checker

CHECK = Checker(quiet=True)


def need(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)
