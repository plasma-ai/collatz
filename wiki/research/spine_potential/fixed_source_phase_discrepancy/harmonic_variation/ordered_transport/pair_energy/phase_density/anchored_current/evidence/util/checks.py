"""Shared optimization-safe obligations for the anchored-current checks."""
from tools import Checker

checker = Checker(quiet=True)

def check(condition, message):
    if not checker.check(str(message), bool(condition)):
        raise AssertionError(message)
