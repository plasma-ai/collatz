"""Optimization-immune exact obligations for finite-horizon evidence."""
from tools import Checker

checker = Checker(quiet=True)

def require(condition, name):
    if not checker.check(name, bool(condition)):
        raise ArithmeticError(name)
