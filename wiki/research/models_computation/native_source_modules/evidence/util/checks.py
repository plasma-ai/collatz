"""Fail on every rejected obligation, including under optimized Python."""
from tools import Checker
CHECK = Checker(quiet=True)

def require(name, condition):
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)
