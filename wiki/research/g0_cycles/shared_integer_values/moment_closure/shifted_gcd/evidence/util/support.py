"""Explicit, optimization-immune obligations shared by the finite checks."""
from tools import Checker

checker = Checker(quiet=True)

def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)
