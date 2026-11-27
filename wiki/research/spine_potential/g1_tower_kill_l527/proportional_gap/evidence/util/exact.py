"""Checks that remain active under optimized Python."""

from __future__ import annotations


def require(condition, message):
    if not condition:
        raise ValueError(message)
