"""Shared paths and optimization-immune exact obligations."""
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parent.parent
OUT = EVIDENCE / "output"
ASSETS = EVIDENCE / "assets"
OUT.mkdir(exist_ok=True)


def require(condition, message="exact obligation"):
    if not condition:
        raise AssertionError(message)
