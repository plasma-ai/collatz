"""Exact arithmetic and shared author-check harness for ordered source blocks."""
from fractions import Fraction as F
from pathlib import Path
import sys
from flint import fmpq, fmpq_mat
from tools import Checker

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir())
OUTPUT = Path(__file__).resolve().parents[1] / 'output'
OUTPUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / 'wiki/theory/g1_tower/L3356_short_contact_primitive_witness/evidence/util'))
import kernel as k

CHECKER = Checker(quiet=True)

def check(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise RuntimeError(message)

def fq(x):
    return k.c.Q.fq(x)

def scalar(x):
    return fq(x[0, 0])

def qf(x):
    x = F(x)
    return fmpq(x.numerator, x.denominator)

def qm(rows):
    return fmpq_mat([[qf(x) for x in row] for row in rows])
