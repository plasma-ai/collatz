"""Exact obligations remain active under Python optimization."""

from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)


def require(condition, detail):
    if not condition:
        raise ValueError(detail)
