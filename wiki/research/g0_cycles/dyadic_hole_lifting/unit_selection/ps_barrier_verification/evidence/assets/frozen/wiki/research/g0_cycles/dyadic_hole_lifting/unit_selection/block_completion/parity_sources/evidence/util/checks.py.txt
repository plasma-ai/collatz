"""Optimization-safe checks and retained literal inputs."""
from pathlib import Path
import json
from tools import Checker
HOME = Path(__file__).resolve().parent.parent
ASSETS = HOME / "assets"
OUTPUT = HOME / "output"
CHECKER = Checker(quiet=True)
def require(ok, message):
    CHECKER.check(message, bool(ok))
    if not ok:
        raise ArithmeticError(message)
def load_word(K, E, seed):
    word = json.loads((ASSETS / f"word_{K}_{seed}.json").read_text())
    require(isinstance(word, list) and len(word)==K, "retained word length")
    require(all(type(a) is int and 1<=a<=6 for a in word), "literal bounded exponents")
    require(sum(word)==E, "retained exponent sum")
    return word
