"""Explicit, optimization-immune mathematical evidence checks."""
from tools import Checker
checker=Checker(quiet=True)
def require(condition,message="mathematical obligation"):
    if not checker.check(message,bool(condition)):
        raise RuntimeError(message)
