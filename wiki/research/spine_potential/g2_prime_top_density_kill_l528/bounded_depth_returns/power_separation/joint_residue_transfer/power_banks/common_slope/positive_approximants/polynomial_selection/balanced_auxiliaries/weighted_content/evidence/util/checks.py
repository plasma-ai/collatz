"""Checks remain active under Python optimization."""

from tools import Checker

CHECKER = Checker(quiet=True)


def require(name, condition, detail=""):
    if not CHECKER.check(name, bool(condition), str(detail)):
        raise ValueError(f"{name}: {detail}")
