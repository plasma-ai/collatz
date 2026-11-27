"""Full integer image of several complete affine mode-kernel directions.

Every row is first made primitive at the original X.  LLL combinations are
checked against their exact integer lifts; no saturation or shortest claim.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
sys.path.insert(
    0, str(ROOT / 'wiki/theory/g1_tower/L3981_two_prime_complete_price/evidence/util')
)
import digit_price as dp

check = dp.gd.check

import itertools
import math
import sys
import time
from pathlib import Path

from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mode_annihilator as ma

dp, sh, Q = (ma.dp, ma.sh, ma.Q)


def record_vector(co, lift, inputs, cutoff):
    check(
        co
        == [sum(lift[i] * inputs[i][j] for i in range(len(inputs))) for j in range(2)],
        'image.py: co == [sum(lift[i] * inputs[i][j] for i in range(len(inputs))) for j in range(2)]',
    )
    g = math.gcd(*co)
    if not g:
        return None
    co = [x // g for x in co]
    if co[1] < 0:
        co = [-x for x in co]
        lift = [-x for x in lift]
    check(math.gcd(*co) == 1, 'image.py: math.gcd(*co) == 1')
    norm = sum(abs(x) for x in co)
    poly = sh.Poly(co)
    bits = max(cutoff + 1024, norm.bit_length() + 1024, 8192)
    for extra in (0, 257):
        val = sh.evalmod(poly, dp.source(bits + extra), 1 << bits + extra)
        check(val, 'image.py: val')
        h = sh.valuation(val, 2)
        if not extra:
            H = h
        else:
            check(h == H, 'image.py: h == H')
    check(
        cutoff - sh.valuation(g, 2) <= H,
        'image.py: H >= cutoff - sh.valuation(g, 2)',
    )
    integer_root = co[1] != 0 and -co[0] % co[1] == 0 and (-co[0] // co[1] > 0)
    return dict(
        coefficients=list(map(str, co)),
        input_lift=list(map(str, lift)),
        lift_divisor=str(g),
        H=H,
        norm_bits=math.log2(norm),
        gain=H - math.log2(norm),
        positive_gain=norm < 1 << H,
        positive_coefficient_guard=all(x >= 0 for x in co),
        integer_root_guard=not integer_root,
        affine_root=str(-Q(co[0], co[1])) if co[1] else None,
        bits=bits,
    )


def run(N, starts, kind='modes', align=False):
    ts = time.monotonic()
    records = [ma.run(N, a, kind) for a in starts]
    precision = max(z['H'] for z in records) if align else min(z['H'] for z in records)
    inputs = [
        [int(c) * (1 << max(0, precision - z['H'])) for c in z['coefficients']]
        for z in records
    ]
    lattice, transform = fmpz_mat(inputs).lll(transform=True)
    check(
        transform * fmpz_mat(inputs) == lattice,
        'image.py: transform * fmpz_mat(inputs) == lattice',
    )
    rows = []
    lifts = []
    for i in range(lattice.nrows()):
        row = [int(lattice[i, j]) for j in range(2)]
        if any(row):
            rows.append(row)
            lifts.append([int(transform[i, j]) for j in range(len(inputs))])
    check(len(rows) == 2, 'image.py: len(rows) == 2')
    index = math.gcd(
        *(
            inputs[i][0] * inputs[j][1] - inputs[i][1] * inputs[j][0]
            for i, j in itertools.combinations(range(len(inputs)), 2)
        )
    )
    check(
        abs(rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]) == index,
        'image.py: abs(rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0]) == index',
    )
    i2, i3 = (sh.valuation(index, 2), sh.valuation(index, 3))
    odd = index // (2**i2 * 3**i3)
    candidates = []
    for a, b in itertools.product(range(-3, 4), repeat=2):
        if math.gcd(a, b) != 1:
            continue
        co = [a * rows[0][j] + b * rows[1][j] for j in range(2)]
        lift = [a * lifts[0][j] + b * lifts[1][j] for j in range(len(inputs))]
        z = record_vector(co, lift, inputs, precision)
        if z and z['integer_root_guard']:
            candidates.append(z)
    best = max(candidates, key=lambda z: z['gain'])
    pos = [z for z in candidates if z['positive_coefficient_guard']]
    return dict(
        N=N,
        starts=starts,
        kind=kind,
        align=align,
        precision=precision,
        inputs=records,
        rows=[list(map(str, row)) for row in inputs],
        reduced_basis=[list(map(str, row)) for row in rows],
        basis_lifts=[list(map(str, row)) for row in lifts],
        index=str(index),
        index_v2=i2,
        index_v3=i3,
        index_6free=str(odd),
        index_6free_bits=math.log2(odd),
        best=best,
        best_positive=max(pos, key=lambda z: z['gain']) if pos else None,
        elapsed=time.monotonic() - ts,
    )
