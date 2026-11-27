"""Failing evidence obligations, including under Python optimization."""

from tools import Checker

checker = Checker(quiet=True)


def require(ok, label):
    if not checker.check(label, bool(ok)):
        raise AssertionError(label)
