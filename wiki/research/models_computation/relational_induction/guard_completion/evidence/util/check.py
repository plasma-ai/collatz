"""Shared exact check protocol and corpus-relative word input."""
from pathlib import Path
from tools import Checker
CHECK = Checker(quiet=True)
ROOT = Path(__file__).resolve().parents[7]
WORDS = ROOT/'wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json'
def require(condition, label):
    if not CHECK.check(str(label), bool(condition)):
        raise ValueError(label)
