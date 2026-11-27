"""Shared exact arithmetic; all retained inputs resolve inside the corpus."""
from pathlib import Path
import importlib.util
import sys
from math import gcd
from flint import fmpz_poly
HERE = Path(__file__).resolve().parents[1]
ASSETS = HERE / 'assets'
OUTPUT = HERE / 'output'
OUTPUT.mkdir(exist_ok=True)
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
source = HERE.parents[1] / 'evidence/util/common.py'
spec = importlib.util.spec_from_file_location('trace_balance_arithmetic', source)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
M, C, require = base.M, base.C, base.require
params, kernel_basis, pair_rows, lll = base.params, base.kernel_basis, base.pair_rows, base.lll
load_basis = base.load_basis
sys.set_int_max_str_digits(0)

def norm2(pair):
    return sum(int(x)**2 for p in pair for x in p.coeffs())

def egcd(a, b):
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r-q*r
        old_s, s = s, old_s-q*s
        old_t, t = t, old_t-q*t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    return old_r, old_s, old_t
