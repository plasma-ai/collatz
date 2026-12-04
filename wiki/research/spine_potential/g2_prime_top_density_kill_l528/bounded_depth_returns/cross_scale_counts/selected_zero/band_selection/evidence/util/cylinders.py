"""Load the canonical complete affine cylinders by repository-relative path."""

import importlib.util
from functools import lru_cache
from pathlib import Path

SOURCE = (
    Path(__file__).resolve().parents[5]
    / 'affine_translation_energy/evidence/util/arithmetic.py'
)
SPEC = importlib.util.spec_from_file_location('band_affine_cylinders', SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError('canonical affine cylinder module is unavailable')
ARITHMETIC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ARITHMETIC)
future_set = lru_cache(None)(ARITHMETIC.future_set)
past_set = lru_cache(None)(ARITHMETIC.past_set)
direct_future = ARITHMETIC.direct_future
direct_past = ARITHMETIC.direct_past
targets = ARITHMETIC.targets
valuation = ARITHMETIC.valuation
require = ARITHMETIC.require


def forward_state(word):
    """Return complete shortcut cost, odd cost and forward deposit."""
    length = odds = deposit = 0
    for depth in word:
        require(depth in (2, 3), 'forward depth alphabet')
        deposit = 3**depth * deposit + 2 ** (length + depth)
        length, odds = length + depth + 1, odds + depth
    return length, odds, deposit


def backward_state(word):
    """Read depths from the current point toward its oldest predecessor."""
    length = odds = deposit = 0
    for depth in word:
        require(depth in (2, 3), 'backward depth alphabet')
        deposit = 2 ** (depth + 1) * deposit + 2**depth * 3**odds
        length, odds = length + depth + 1, odds + depth
    return length, odds, deposit
