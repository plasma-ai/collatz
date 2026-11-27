"""Optimization-safe exact obligations, used inside computational reductions."""

from __future__ import annotations

COUNT = 0


def require(condition, detail='Exact mathematical obligation failed'):
    global COUNT
    if not condition:
        raise ValueError(str(detail))
    COUNT += 1
