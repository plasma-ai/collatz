"""Checks remain active under optimized Python."""

_checker = None


def bind(checker):
    global _checker
    _checker = checker


def require(condition, label):
    if _checker is not None:
        _checker.check(str(label), bool(condition))
    if not condition:
        raise ValueError(str(label))
