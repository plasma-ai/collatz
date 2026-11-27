"""Checks remain active under Python optimization."""


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)
