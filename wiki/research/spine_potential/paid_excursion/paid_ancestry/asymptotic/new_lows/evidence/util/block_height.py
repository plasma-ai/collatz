"""Exact native arithmetic; all obligations raise under python -O.

Coefficients and carries use integers and Fraction. Floating values in returned
diagnostics are never used to decide a mathematical check.
"""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
sys.set_int_max_str_digits(0)


def valuation2(n):
    return (n & -n).bit_length() - 1

def full_runs(m, count):
    out = []
    n = m
    if not n & 1:
        raise RuntimeError('Exact obligation failed: n & 1')
    for _ in range(count):
        k = valuation2(n + 1)
        v = n + 1 >> k
        peak = 3 ** k * v - 1
        e = valuation2(peak)
        end = peak >> e
        if not (k >= 1 and e >= 1 and v & 1 and end & 1):
            raise RuntimeError('Exact obligation failed: k >= 1 and e >= 1 and v & 1 and end & 1')
        if not (peak + 1) * (1 << k) == 3 ** k * (n + 1):
            raise RuntimeError('Exact obligation failed: (peak + 1) * (1 << k) == 3 ** k * (n + 1)')
        if not end + 1 <= peak + 1:
            raise RuntimeError('Exact obligation failed: end + 1 <= peak + 1')
        out.append((n, k, e, peak, end))
        n = end
    return out
