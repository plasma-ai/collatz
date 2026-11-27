"""Shared fatal checks for the retained exact finite probes."""

from tools import Checker

CHECK = Checker(quiet=True)


def require(condition: bool, label: str) -> None:
    """Preserve every check under optimized Python."""
    if not CHECK.check(label, bool(condition)):
        raise RuntimeError(label)
