"""Optimization-safe obligations shared by the finite evidence legs."""

from tools import Checker

checks = Checker(quiet=True)


def require(condition, detail='exact obligation'):
    if not checks.check(detail, bool(condition)):
        raise ValueError(detail)
