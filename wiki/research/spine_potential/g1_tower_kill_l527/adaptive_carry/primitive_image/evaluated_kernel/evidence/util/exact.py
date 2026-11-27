"""Explicit obligations, including under optimized Python."""
from tools import Checker

CHECKS = Checker()

def require(condition, message):
    if not condition:
        CHECKS.check(str(message), False)
        raise ArithmeticError(message)
