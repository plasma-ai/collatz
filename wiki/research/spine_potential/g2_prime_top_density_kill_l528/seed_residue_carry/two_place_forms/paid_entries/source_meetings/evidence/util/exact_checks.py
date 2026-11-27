"""Optimization-immune checks shared by the finite evidence helpers."""
from tools import Checker

checker = Checker(quiet=True)

def require(condition, label="exact arithmetic obligation"):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)
