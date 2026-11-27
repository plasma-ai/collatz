"""Failure guards remain active under Python optimization."""


def require(condition, message):
    if not condition:
        raise ValueError(message)
