"""Portable input paths and obligations active under optimized Python."""
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
REPOSITORY = next(p for p in EVIDENCE.parents if (p / 'pyproject.toml').is_file())
OUTPUT = EVIDENCE / 'output'


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)
