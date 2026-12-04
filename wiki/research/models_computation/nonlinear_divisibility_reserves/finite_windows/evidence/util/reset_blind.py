"""Actual ternary reset preserves q(2m) in the binary climb construction."""
from __future__ import annotations

import importlib.util
import json
import random
from fractions import Fraction
from pathlib import Path

from .check import orbit, parity, require, val

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
spec = importlib.util.spec_from_file_location(
    'state_model',
    ROOT
    / 'wiki/theory/models_computation/L9883_local_feature_circulation/evidence/util/model.py',
)
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
table = model.transition_table()


def state(n):
    q = 0
    for d in model.ternary(n):
        q = table[q][d]
    return q


def build(m, c0, C, beta, offsets):
    h = m.bit_length()
    L = (beta.numerator * h + beta.denominator - 1) // beta.denominator
    J = c0 + L
    M = 3**8
    b = M.bit_length()
    g = J - 2 * C - b - 1
    require(g >= 8, 'full native ternary reset in the odd run')
    low = m % (1 << C)
    pattern = [1] * g + [0] + parity(low, C)
    r = low
    for pos, bit in enumerate(pattern, C):
        if parity(r, pos + 1)[pos] != bit:
            r += 1 << pos
    W = C + len(pattern)
    require(W + b == J, 'free high bits stay in the original blind window')
    base = (m >> J << J) + r
    z = (((M - 1) // 2 - base) * pow(2**W, -1, M)) % M
    mp = base + (z << W)
    require(z < 1 << b and mp.bit_length() == h, 'bounded compatible lift')
    require((mp ^ m) >> J == 0 and (mp ^ m) % (1 << c0) == 0, 'original binary window')
    require((2 * mp + 1) % M == 0, 'one literal source with ternary suffix')
    D = C + g + 1
    values = orbit(mp, D)
    require(len(values) == D + 1 and min(values) > 1, 'actual unhalted path')
    y = values[-1]
    require(
        y % (1 << C) == low and (2 * y + 1) % M == 0,
        'landing in the same binary and ternary fibre',
    )
    require(y.bit_length() > h and y % 2 and y % 3, 'larger odd unit landing')
    require(
        state(2 * m) == state(2 * mp) == state(2 * y) == 41,
        'same actual terminal state',
    )
    require(
        all(val(m + a) == val(mp + a) == val(y + a) for a in offsets),
        'same actual centre valuations',
    )
    return {
        'h': h,
        'g': g,
        'D': D,
        'landing_height': y.bit_length(),
        'm': m,
        'inserted': mp,
        'landing': y,
        'state': 41,
        'free_bits': b,
        'source_lift': z,
    }


def run():
    for q in range(len(table)):
        s = q
        for _ in range(8):
            s = table[s][2]
        require(s == 41, 'eight 2 digits reset every reachable state')
    rng = random.Random(7149)
    offsets = (0, 1, 5, 10, -1000, 1987)
    rows = []
    M = 3**8
    for h in (128, 256, 512):
        for _ in range(8):
            while True:
                m = rng.getrandbits(h) | (1 << (h - 1)) | 1
                m += 2 * ((((M - 1) // 2 - m) * pow(2, -1, M)) % M)
                if m.bit_length() == h and all(val(m + a) < 12 for a in offsets):
                    break
            rows.append(build(m, 1, 12, Fraction(1, 2), offsets))
    (HERE / 'reset_results.json').write_text(json.dumps(rows, indent=2) + '\n')
    return {
        'rows': rows,
        'reset_states': len(table),
        'literal_paths': len(rows),
        'length_pairs': sorted({(row['h'], row['landing_height']) for row in rows}),
    }
