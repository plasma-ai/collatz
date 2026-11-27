"""Optimization-immune guards and portable paths for the word evidence."""
from pathlib import Path
from tools import Checker

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2]
ROOT = next(parent for parent in HERE.parents if (parent / 'pyproject.toml').is_file())
OUT = HERE.parent / 'output'
OUT.mkdir(exist_ok=True)
checker = Checker(quiet=True)


def require(condition, description):
    """Record each obligation and stop immediately on a failed obligation."""
    if not checker.check(description, bool(condition)):
        raise ValueError(description)
