"""Exact inputs and disposable outputs for the local evidence."""
from pathlib import Path
BASE = Path(__file__).resolve().parents[1]
ASSETS = BASE / 'assets'
OUT = BASE / 'output'
OUT.mkdir(exist_ok=True)

def require(condition, detail='obligation failed'):
    if not condition:
        raise ArithmeticError(detail)
