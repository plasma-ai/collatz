"""Shared non-optional exact obligations, including under python -O."""

from tools import Checker

CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)
