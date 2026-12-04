"""Mathematical checks that stay active under optimized Python."""

from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, detail):
    if not CHECKER.check(str(detail), bool(condition)):
        raise ValueError(detail)
