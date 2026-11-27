"""Explicit mathematical checks that remain active under optimization."""
from tools import Checker

details = Checker(quiet=True)


def require(condition, name, detail=""):
    if not details.check(name, bool(condition), str(detail)):
        raise ArithmeticError(name + ": " + str(detail))
