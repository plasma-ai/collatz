"""Optimization-safe exact obligations for the auxiliary-form diagnostics."""
from tools import Checker

checker = Checker(quiet=True)

def need(condition, name):
    if not checker.check(name, bool(condition)):
        raise ArithmeticError(name)
