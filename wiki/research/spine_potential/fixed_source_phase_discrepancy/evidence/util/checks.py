"""Shared optimization-safe obligations for the finite evidence."""

from tools import Checker

checker = Checker(quiet=True)


def need(ok, data):
    """Record an obligation and stop immediately on a failed one."""
    if not checker.check(str(data), bool(ok)):
        raise ValueError(f"Failed obligation: {data}")
