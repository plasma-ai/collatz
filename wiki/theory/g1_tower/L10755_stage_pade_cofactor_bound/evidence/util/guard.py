"""Optimization-immune author evidence guard."""
from tools import Checker
CHECKER=Checker(quiet=True)
def require(condition,message):
    if not CHECKER.check(message,bool(condition)):
        raise ArithmeticError(message)
