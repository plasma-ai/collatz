"""Optimization-immune mathematical guards and portable evidence paths."""
from pathlib import Path
from tools import Checker

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
OUT = HERE.parent / 'output'
OUT.mkdir(exist_ok=True)
checker = Checker(quiet=True)

def require(condition, description):
    if not checker.check(description, bool(condition)):
        raise ValueError(description)
