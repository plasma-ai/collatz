"""Optimization-safe obligations shared by the finite evidence probes."""
from tools import Checker

checker = Checker(quiet=True)


def require(condition, name):
    """Record every obligation and stop before using a failed premise."""
    if not checker.check(name, bool(condition)):
        raise ValueError(name)
