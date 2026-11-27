"""Explicit finite guards remain active under Python optimization."""
from tools import Checker

checker = Checker(quiet=True)
checks_performed = 0


def require(condition, detail):
    global checks_performed
    checks_performed += 1
    if not checker.check(str(detail), bool(condition)):
        raise ValueError(str(detail))
