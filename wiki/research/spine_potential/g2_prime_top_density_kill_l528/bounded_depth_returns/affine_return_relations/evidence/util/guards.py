"""Explicit mathematical obligations, including under optimized Python."""

from __future__ import annotations


def require(condition, detail):
    if not condition:
        raise ValueError(str(detail))
