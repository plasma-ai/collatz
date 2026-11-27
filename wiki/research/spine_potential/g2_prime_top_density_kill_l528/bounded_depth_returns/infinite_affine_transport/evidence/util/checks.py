"""Optimization-immune internal invariants for the exact algorithms."""


def require(condition, description):
    if not condition:
        raise ValueError(description)
