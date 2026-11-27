"""Explicit arithmetic obligations, active under optimized Python too."""

def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)
