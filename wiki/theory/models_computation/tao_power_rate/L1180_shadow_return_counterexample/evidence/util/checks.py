"""Optimization-immune mathematical preconditions and checks."""
from __future__ import annotations


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)
