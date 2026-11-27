"""Optimization-safe shared checks for the phase-density certificates."""
from tools import Checker
checker = Checker(quiet=True)
def check(condition, message):
    if not checker.check(str(message), bool(condition)):
        raise AssertionError(message)
