"""Failures remain active under optimized Python."""

from __future__ import annotations


def need(condition, message):
    if not condition:
        raise ValueError(message)
