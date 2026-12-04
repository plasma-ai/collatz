"""Shared Checker context for these single-threaded exact evidence legs."""

from __future__ import annotations

from .model import require

_checker = None


def set_checker(checker):
    global _checker
    _checker = checker


def check(condition, label):
    if _checker is None:
        raise RuntimeError('history evidence needs an active Checker')
    require(_checker, label, condition)
