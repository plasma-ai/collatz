"""Explicit arithmetic checks and an ignored output home."""
from pathlib import Path
from tools import Checker

OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
details=Checker(quiet=True)

def require(ok,name):
    if not details.check(str(name),bool(ok)):
        raise ValueError(name)
