"""Explicit obligations and owner-relative storage for exact evidence."""

from pathlib import Path

OWNER = Path(__file__).resolve().parents[1]
OUTPUT = OWNER / 'output'
ASSETS = OWNER / 'assets'


def require(condition, message):
    if not condition:
        raise ValueError(str(message))
