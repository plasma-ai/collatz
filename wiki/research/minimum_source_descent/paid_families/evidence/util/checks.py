"""Fail-closed mathematical obligations, including under Python optimization."""

def need(condition, message="exact mathematical obligation"):
    if not condition:
        raise ValueError(message)
