"""Optimization-safe obligations for mathematical evidence."""

def require(condition, message):
    if not condition:
        raise ValueError(message)
