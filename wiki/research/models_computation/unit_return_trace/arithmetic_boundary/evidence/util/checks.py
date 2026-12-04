"""Checks that remain active with Python optimization enabled."""

def require(condition, detail):
    if not condition:
        raise ValueError(detail)
