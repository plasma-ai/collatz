"""Explicit checks remain active under Python optimization."""
from tools import Checker
CHECKER=Checker(quiet=True)
def require(condition,message):
    if not CHECKER.check(message,bool(condition)):
        raise ArithmeticError(message)
