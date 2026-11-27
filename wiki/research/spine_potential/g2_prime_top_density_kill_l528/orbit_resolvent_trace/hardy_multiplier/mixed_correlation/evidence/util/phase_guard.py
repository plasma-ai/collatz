"""Optimization-immune obligations for finite source-phase evidence."""


def require(condition, message):
    if not condition:
        raise RuntimeError(message)
