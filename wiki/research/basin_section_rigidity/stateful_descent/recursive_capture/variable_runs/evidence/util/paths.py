"""Paths local to the exact variable-run evidence owner."""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1]
ASSETS = HERE / "assets"
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
