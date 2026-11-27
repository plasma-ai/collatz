"""Explicit failure checks shared by this owner's evidence legs."""
from tools import Checker
checker = Checker(quiet=True)
def require(condition, message):
    if not checker.check(message, bool(condition)):
        raise RuntimeError(message)
