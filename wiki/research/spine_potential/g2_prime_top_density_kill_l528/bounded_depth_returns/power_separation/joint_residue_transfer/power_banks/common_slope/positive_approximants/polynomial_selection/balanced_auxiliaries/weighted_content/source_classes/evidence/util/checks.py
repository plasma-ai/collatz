"""The theorem checks remain active under Python optimization."""

from tools import Checker

CHECKER = Checker(quiet=True)


def require(name, condition):
    if not CHECKER.check(name, bool(condition)):
        raise ValueError(name)
