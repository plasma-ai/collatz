"""Fail-fast, optimization-immune checks using the shared harness."""
from tools import Checker

CHECKER = Checker(quiet=True)

def require(ok, description):
    if not CHECKER.check(description, bool(ok)):
        raise ArithmeticError(description)
