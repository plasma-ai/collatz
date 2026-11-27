"""Paths within the committed mathematical owner; outputs are disposable."""
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
PAID = HERE.parent.parent
ROOT = PAID.parents[3]
OUT = HERE / 'output'
ASSETS = HERE / 'assets'
