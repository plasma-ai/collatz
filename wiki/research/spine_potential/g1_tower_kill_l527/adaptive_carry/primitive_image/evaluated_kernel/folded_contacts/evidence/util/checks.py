"""Explicit failure checks, including when Python optimization is enabled."""


def require(condition, message):
    if not condition:
        raise AssertionError(message)
