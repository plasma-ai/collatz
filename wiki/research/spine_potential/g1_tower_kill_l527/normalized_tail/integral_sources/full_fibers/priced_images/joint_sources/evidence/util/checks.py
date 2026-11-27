"""Non-removable mathematical obligations shared by the evidence legs."""

from tools import Checker

CHECKER = Checker(quiet=True)


def ck(value: object, label: str) -> None:
    """Raise on failed obligations, including under optimized Python."""
    if not CHECKER.check(label, bool(value)):
        raise ArithmeticError(label)
