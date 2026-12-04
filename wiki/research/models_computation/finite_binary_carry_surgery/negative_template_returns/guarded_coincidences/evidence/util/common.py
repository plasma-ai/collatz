"""Shared fail-closed obligations for the exact finite checks."""

from __future__ import annotations

from pathlib import Path

from tools import Checker

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
CHECK = Checker(quiet=True)


def require(ok: bool, label: str) -> None:
    """Retain the obligation under optimized Python and stop on failure."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)
