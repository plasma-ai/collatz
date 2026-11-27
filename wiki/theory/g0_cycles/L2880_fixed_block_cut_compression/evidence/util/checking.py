"""Shared, optimization-resistant evidence checks and disposable output home."""

from __future__ import annotations

from pathlib import Path

from tools import Checker

CHECKER = Checker(quiet=True)
OUTPUT = Path(__file__).resolve().parents[1] / 'output'


def require(condition, detail='arithmetic obligation'):
    """Record every obligation and stop on failure, including under python -O."""
    if not CHECKER.check(str(detail), bool(condition)):
        raise ArithmeticError(detail)
