"""Shared failing checks, also active under Python optimization."""
from tools import Checker

checker = Checker(quiet=True)


def require(ok, label, data=None):
    if not checker.check(label, bool(ok), str(data) if data is not None else ''):
        raise AssertionError((label, data))
