"""Checks remain active under python -O."""
from __future__ import annotations


def require(condition, message):
    if not condition:
        raise AssertionError(message)
