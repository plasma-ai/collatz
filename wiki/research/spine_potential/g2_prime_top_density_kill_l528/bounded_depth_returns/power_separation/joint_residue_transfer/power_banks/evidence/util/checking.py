"""Shared exact-obligation recorder, active under python -O."""
from tools import Checker

checks = Checker(quiet=True)


def need(ok, label):
    if not checks.check(label, bool(ok)):
        raise ValueError(label)
