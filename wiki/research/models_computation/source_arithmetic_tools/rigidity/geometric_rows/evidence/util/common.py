"""Exact arithmetic and explicit failures shared by these finite checks."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from fractions import Fraction
from math import gcd
from tools import Checker

BASE = Path(__file__).resolve().parents[1]
NORMAL = BASE.parents[1] / "normal_windows/evidence/util/core.py"
spec = spec_from_file_location("geometric_normal_core", NORMAL)
core = module_from_spec(spec)
spec.loader.exec_module(core)
checker = Checker(quiet=True)


def require(ok, name):
    if not checker.check(str(name), bool(ok)):
        raise ValueError(name)


NATIVE = core.NATIVE
det_odd = core.det_odd
realized = core.realized
word = core.word
rows = core.rows
kernel = core.kernel
rank2 = core.rank2
content_and_cycles = core.content_and_cycles


def full_pair(states, word, row, p, q, chart, k):
    paid = core.full_pair(states, word, row, p, q, chart, k)
    h = chart[2]
    g = paid["full_gcd"]
    R = paid["R"]
    K = paid["guaranteed_K_after_refund"]
    v2 = lambda x: (abs(x) & -abs(x)).bit_length() - 1
    odd = lambda x: abs(x) // 2 ** v2(x)
    price = Fraction(h * q**R * paid["price"], g)
    require(gcd(*paid["primitive_pair"]) == 1, "entire affine content removed")
    require(paid["actual_v2"] >= K, "primitive value meets its conductor")
    require(price >= Fraction(2) ** K, "full original price meets the floor")
    require(
        price / Fraction(2) ** K == Fraction(odd(h) * paid["price"], odd(g) * q**k),
        "complete original odd-price quotient",
    )
    return paid


def word_kernel(w, R, k):
    return rows(kernel([[w[j + i] for i in range(k)] for j in range(R + 1)]))
