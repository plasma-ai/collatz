"""Portable inputs and disposable products of the exact replay."""
from pathlib import Path

EVIDENCE=Path(__file__).resolve().parents[1]
ASSETS=EVIDENCE/'assets'
OUTPUT=EVIDENCE/'output'
OUTPUT.mkdir(exist_ok=True)
ROOT=next(p for p in EVIDENCE.parents if (p/'pyproject.toml').is_file())
