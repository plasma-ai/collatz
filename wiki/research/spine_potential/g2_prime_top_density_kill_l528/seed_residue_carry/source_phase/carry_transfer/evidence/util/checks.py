"""Optimization-safe checks for the declared finite carry experiments."""
from tools import Checker

checker = Checker(quiet=True)

def require(condition, name):
    if not checker.check(name, bool(condition)):
        raise ValueError(name)
