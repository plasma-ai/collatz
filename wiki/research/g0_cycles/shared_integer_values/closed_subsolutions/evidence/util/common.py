"""Paths and explicit exact checks, including under optimized Python."""

from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
ASSETS = BASE / 'assets'
OUTPUT = BASE / 'output'


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def critical_word():
    k, total = 47468, 75235
    marks = [int(i in {1, 5, 6, 11}) for i in range(k)]
    balanced = [(total * (i + 1) + k - 1) // k -
                (total * i + k - 1) // k for i in range(k)]
    return [balanced[i] + marks[(i + 1) % k] - marks[i] for i in range(k)]
