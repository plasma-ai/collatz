"""Shared always-active obligations."""
from tools import Checker

checker = Checker(quiet=True)

def require(condition, description):
    if not checker.check(description, bool(condition)):
        raise ArithmeticError(description)
