"""Explicit checks and paths shared by the finite block-completion probes."""
from pathlib import Path
import json
from tools import Checker

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
HOME = Path(__file__).resolve().parent.parent
ASSETS = HOME / "assets"
OUTPUT = HOME / "output"
SPARSE_WORD = HOME.parents[1] / "sparse_sources/evidence/assets/source190537.json"
CHECKER = Checker(quiet=True)

def require(ok, message):
    CHECKER.check(message, bool(ok))
    if not ok:
        raise ArithmeticError(message)

def load(name):
    word = json.loads((ASSETS / (name + ".json")).read_text())
    require(isinstance(word, list) and bool(word), "nonempty exponent word")
    require(all(type(a) is int and a > 0 for a in word), "literal positive integer exponents")
    return word
