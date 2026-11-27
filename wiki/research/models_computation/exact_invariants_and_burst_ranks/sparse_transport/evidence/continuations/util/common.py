"""Optimization-immune checks shared by this evidence suite."""

from __future__ import annotations

_checker = None


def bind(checker):
    global _checker
    _checker = checker


def require(condition, label):
    if _checker is not None:
        _checker.check(label, bool(condition))
    if not condition:
        raise ValueError(label)
