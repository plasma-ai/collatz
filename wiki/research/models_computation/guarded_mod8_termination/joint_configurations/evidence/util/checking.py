"""Small invariant guard; failures are caught and reported by tools.Checker."""
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / 'output'


def require(condition, detail):
    if not condition:
        raise ValueError(str(detail))
