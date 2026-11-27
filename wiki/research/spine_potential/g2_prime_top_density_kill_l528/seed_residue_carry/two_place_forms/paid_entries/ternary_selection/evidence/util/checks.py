"""Optimization-immune mathematical guards used by Checker evidence legs."""


def require(condition, message):
    if not condition:
        raise ValueError(message)
