"""Shared, optimization-safe obligations and disposable output paths."""

from pathlib import Path
from tools import Checker

CHECK = Checker(quiet=True)
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / 'output'


def need(condition, label):
    """Fail immediately when a required mathematical obligation fails."""
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)
