"""Shared exact-obligation recorder for the finite evidence legs."""

from tools import Checker

checker = Checker(quiet=True)


def check(ok, message):
    if not checker.check(message, bool(ok)):
        raise ArithmeticError(message)
