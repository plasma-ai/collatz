"""Named exact obligations, including under optimized Python."""

from tools import Checker

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(str(label), bool(condition)):
        raise ValueError(label)
