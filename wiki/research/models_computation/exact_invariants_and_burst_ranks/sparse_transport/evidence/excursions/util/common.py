"""Optimization-immune obligations shared by exact excursion checks."""

_checker = None


def bind(checker):
    global _checker
    _checker = checker


def require(condition, label):
    if _checker is not None:
        _checker.check(label, bool(condition))
    if not condition:
        raise RuntimeError(label)
