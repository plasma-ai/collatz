"""Obligations remain active under Python optimization."""


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)
