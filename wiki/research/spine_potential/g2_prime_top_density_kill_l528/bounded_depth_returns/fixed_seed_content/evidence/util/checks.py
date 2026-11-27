"""Fail-fast obligations sharing the repository evidence harness."""
from tools import Checker

checker = Checker(quiet=True)


def require(condition, label):
    """Record every obligation even under Python optimization."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)
