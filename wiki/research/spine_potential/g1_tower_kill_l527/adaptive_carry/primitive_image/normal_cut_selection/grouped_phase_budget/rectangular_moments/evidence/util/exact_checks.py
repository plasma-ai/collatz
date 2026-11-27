"""Named exact obligations, active with or without Python optimization."""
from tools import Checker

CHECKS = Checker(quiet=True)


def require(condition, detail):
    if not CHECKS.check(str(detail), bool(condition)):
        raise ValueError(detail)
