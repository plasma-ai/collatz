"""Explicit mathematical checks; optimization must not remove them."""


def need(condition, message):
    if not condition:
        raise ValueError(message)
