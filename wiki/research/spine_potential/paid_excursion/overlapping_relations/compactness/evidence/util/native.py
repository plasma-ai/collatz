"""Reuse the retained literal orbit and saturated-kernel implementation."""

import sys
from pathlib import Path

PARENT_ASSETS = Path(__file__).resolve().parents[3] / 'evidence' / 'assets'
sys.path.insert(0, str(PARENT_ASSETS.parent / 'util'))
from core import kernel as kernel_basis, orbit as _orbit


def orbit(m, blocks, a=3):
    return _orbit(m, blocks, a)


def raw_rows(b, O, h, K):
    return [
        [b[i + j] * 3 ** (O[i + K + 1] + O[j] - O[i + j + 1]) for j in range(K + 1)]
        for i in range(h)
    ]
