"""Explicit evidence obligations, preserved under Python optimization."""

from tools import Checker

checker = Checker(quiet=True)


def require(condition, description):
    """Record each obligation and stop on failure rather than using assert."""
    if not checker.check(description, bool(condition)):
        raise ValueError('Evidence obligation failed: ' + description)
