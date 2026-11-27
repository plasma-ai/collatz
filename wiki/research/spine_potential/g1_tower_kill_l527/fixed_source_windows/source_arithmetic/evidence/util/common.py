"""Paths and exact source arithmetic shared by these finite checks."""
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
ROOT = BASE.parents[4]
OUT = HERE.parent / 'output'
OUT.mkdir(exist_ok=True)
ASSETS = HERE.parent / 'assets'
SPEC = importlib.util.spec_from_file_location('source_price_model', BASE / 'pade_flags/evidence/util/model.py')
model = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)
exact = model.exact
