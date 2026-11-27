"""Optimization-immune mathematical obligations."""

from tools import Checker

checker = Checker(quiet=True)


def require(condition, name):
    if not checker.check(str(name), bool(condition)):
        raise ValueError('failed mathematical obligation: ' + str(name))
