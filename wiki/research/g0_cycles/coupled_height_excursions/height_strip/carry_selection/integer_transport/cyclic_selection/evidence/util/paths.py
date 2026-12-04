"""Repository-relative inputs and disposable output for cyclic selection."""
from pathlib import Path
import json

HERE=Path(__file__).resolve().parents[1]
OUT=HERE/'output'
ASSETS=HERE/'assets'
ROOT=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
EV=HERE.parents[1]/'evidence'
SOURCE_CONTROLS=ROOT/'wiki/theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/evidence/assets/controls.json'


def half_sources():
    return [dict(f=r['d'],word=r['exponents'],values=r['values'])
            for r in json.loads(SOURCE_CONTROLS.read_text())]
