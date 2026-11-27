"""Obligations that remain active under optimized Python."""


def require(condition, description):
    if not condition:
        raise ValueError(description)
