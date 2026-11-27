"""Explicit failure guards, including under optimized Python."""

from __future__ import annotations


def ensure(condition, message):
    if not condition:
        raise AssertionError(message)
