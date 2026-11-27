"""Portable paths and obligations that remain active under Python -O."""
from pathlib import Path
ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
OUTPUT = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
OUTPUT.mkdir(exist_ok=True)
def need(ok, detail):
    if not ok:
        raise ValueError(detail)
