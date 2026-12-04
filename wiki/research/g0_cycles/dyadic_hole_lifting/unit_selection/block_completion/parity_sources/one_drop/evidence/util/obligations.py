"""Optimization-safe obligations shared by the finite evidence helpers."""
from tools import Checker

CHECKER = Checker()


def require(ok, message):
    if not CHECKER.check(str(message), bool(ok)):
        raise ArithmeticError(message)
