"""Exact obligations remain active under Python optimization."""

from tools import Checker

checks = Checker(quiet=True)


def require(condition, detail="exact obligation"):
    if not checks.check(str(detail), bool(condition)):
        raise ValueError(detail)
