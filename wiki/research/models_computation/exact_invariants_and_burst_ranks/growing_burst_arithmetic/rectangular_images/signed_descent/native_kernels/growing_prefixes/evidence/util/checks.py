"""Named exact checks remain active under optimized Python."""
from tools import Checker

checker = Checker(quiet=True)


def need(ok, name):
    if not checker.check(name, bool(ok)):
        raise ValueError(name)
