"""Exact affine arithmetic, using the retained actual-return constructor."""

import importlib.util
from fractions import Fraction as F
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists())
ARITHMETIC = ROOT / 'wiki/research/g0_cycles/shared_integer_values/cyclic_return_decoders/evidence/util/arithmetic.py'
SPEC = importlib.util.spec_from_file_location('actual_return_arithmetic', ARITHMETIC)
if SPEC is None or SPEC.loader is None:
    raise ImportError(str(ARITHMETIC))
arithmetic = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(arithmetic)
require = arithmetic.require
core6 = arithmetic.core6
decode = arithmetic.decode
targets = arithmetic.targets
cycle_from_word = arithmetic.cycle
source = arithmetic.b_source
numerator = arithmetic.numerator


def P(a):
    return a + 4, a + 8, 3**(a + 4) + 2**(a + 1)


def comp(*maps):
    return arithmetic.compose(maps)


def words(k, total):
    return (n for _, n in targets(k, total))


def fold(h, pads):
    lam, mu = h
    k, total, c = comp(*map(P, pads))
    n = lam*c + mu*(2**total - 3**k)
    return decode(n.numerator, k, total) if n.denominator == 1 else None


def identity(h, hh, pads, word):
    lam, mu = h
    ll, mm = hh
    k, total, c = comp(*map(P, pads))
    kw, ew, cw = len(word), sum(word), numerator(word)
    require(ll*F(3**k, 2**total) == F(3**kw, 2**ew)*lam, 'affine slope identity')
    require(ll*F(c, 2**total)+mm == F(3**kw*mu+cw, 2**ew), 'affine constant identity')


def valuation(n, p):
    if not n:
        return float('inf')
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count
