"""Always-active exact obligations shared by the finite replay."""
from tools import Checker

checker = Checker(quiet=True)


def require(condition, description):
    if not checker.check(description, bool(condition)):
        raise ArithmeticError(description)
