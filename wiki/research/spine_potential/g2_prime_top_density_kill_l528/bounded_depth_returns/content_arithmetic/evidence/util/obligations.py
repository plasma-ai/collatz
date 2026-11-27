"""Exact obligations remain active under optimized Python."""


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)
