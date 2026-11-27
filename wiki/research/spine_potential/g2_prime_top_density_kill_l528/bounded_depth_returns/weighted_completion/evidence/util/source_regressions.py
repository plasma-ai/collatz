"""Small exact retained controls, without rerunning the seed census."""

from __future__ import annotations

from pathlib import Path

from .common import need

OWNER = Path(__file__).resolve().parents[1]
import json
import math
import random
from fractions import Fraction as Q
from pathlib import Path

from flint import fmpq_poly, fmpz_mat

from .return_data import data
from .return_pairs import pair


def run():
    rows = [[int('101000'[(i + j) % 6]) for j in range(6)] for i in range(6)]
    need(
        abs(int(fmpz_mat(rows).det())) == 4,
        'source_regressions: abs(int(fmpz_mat(rows).det())) == 4',
    )
    augmented = fmpz_mat(rows + [[1] * 6]).hnf()
    need(
        math.prod(int(augmented[i, i]) for i in range(6)) == 2,
        'source_regressions: math.prod((int(augmented[i, i]) for i in range(6))) == 2',
    )
    target = [1, 0, 0, 0, 0, 0]
    need(
        all(
            -rows[0][j] - rows[2][j] + rows[4][j] + 2 * target[j] == 0 for j in range(6)
        ),
        'source_regressions: all((-rows[0][j] - rows[2][j] + rows[4][j] + 2 * target[j] == 0 for j in range(6)))',
    )
    need(
        all(sum(r) % 2 == 0 for r in rows) and sum(target) % 2,
        'source_regressions: all((sum(r) % 2 == 0 for r in rows)) and sum(target) % 2',
    )
    for mask in range(1, 32, 2):
        state, seen, period = (1, set(), [])
        while state not in seen:
            seen.add(state)
            period.append(state & 1)
            state = state >> 1 | (state & mask).bit_count() % 2 << 4
        if len(period) == 31 and state == 1:
            break
    need(len(period) == 31, 'source_regressions: len(period) == 31')
    bits = [period[j % 31] for j in range(156)]
    rng = random.Random(415400 + 100 * 48 + 5)
    for i in range(144, 156):
        bits[i] = rng.randrange(2)
    mat = [[bits[i + j] for j in range(48)] for i in range(97)] + [[1] * 48]
    need(fmpz_mat(mat).rank() == 31, 'source_regressions: fmpz_mat(mat).rank() == 31')
    need(
        all(bits[i + 6] == bits[i + 37] for i in range(97)),
        'source_regressions: all((bits[i + 6] == bits[i + 37] for i in range(97)))',
    )
    need(bits[114] != bits[145], 'source_regressions: bits[114] != bits[145]')
    cyclic = []
    for fixture in json.loads((OWNER / 'assets/cyclic_periods.json').read_text()):
        m = fixture['m']
        p = fixture['period']
        ones = sum(p)
        gcd, inv, _ = fmpq_poly(p).xgcd(fmpq_poly([-1] + [0] * (m - 1) + [1]))
        need(gcd.degree() == 0, 'source_regressions: gcd.degree() == 0')
        us = [Q(str(inv[j])) for j in range(m)]
        order = math.lcm(
            *(v.denominator for v in [u - us[0] for u in us] + [ones * us[0]])
        )
        need(
            order == fixture['least_target_multiplier'],
            "source_regressions: order == fixture['least_target_multiplier']",
        )
        cyclic.append(dict(m=m, target_order=str(order)))
    W = json.loads((OWNER / 'assets/scalar_firing.json').read_text())
    P, D = (243, 128)
    ys = [4]
    for _ in range(60):
        ys.append((P * ys[-1] + D - 1) // D)
    ds = [D * b - P * a for a, b in zip(ys, ys[1:])]
    gam, t = (W['gam'], W['t'])
    need(
        len(gam) == 37 and sum(map(abs, gam)) == 476 and (t == 7015),
        'source_regressions: len(gam) == 37 and sum(map(abs, gam)) == 476 and (t == 7015)',
    )
    need(
        115 * sum((g * z for g, z in zip(gam, ys))) + t == 0,
        'source_regressions: 115 * sum((g * z for g, z in zip(gam, ys))) + t == 0',
    )
    vals = [sum((g * ds[i + s] for i, g in enumerate(gam))) - t for s in range(17)]
    need(vals == [0] * 16 + [-256], 'source_regressions: vals == [0] * 16 + [-256]')
    filt = [P, -P - D, D]
    source = sum((g * P**i * D ** (2 - i) for i, g in enumerate(filt)))
    val = sum((g * z for g, z in zip(filt, ys)))
    need(
        source == 0 and val == ds[1] - ds[0] and (val != 0),
        'source_regressions: source == 0 and val == ds[1] - ds[0] and (val != 0)',
    )
    Dsigned = data('signed', 5, 12)
    signed = []
    for shift in range(6):
        F = pair(Dsigned, [shift, 3 + shift], [1, -1])
        need(F[2] == 0 and F[0] != 0, 'source_regressions: F[2] == 0 and F[0] != 0')
        signed.append(F[0])
    q3 = (3 - 1) // 2
    q5 = (5 - 1) // 2
    need(q3 == 1 and q5 == 2, 'source_regressions: q3 == 1 and q5 == 2')
    need(Q(3125, 128) > Q(243, 128), 'source_regressions: Q(3125, 128) > Q(243, 128)')
    out = dict(
        index_two=True,
        six_cyclic_determinant=4,
        augmented_index=2,
        rank31=True,
        lfsr_mask=mask,
        cyclic=cyclic,
        seed_four_zero=True,
        seed_four_first_defect=-256,
        source_filter=dict(
            coefficients=filt,
            source=source,
            value=val,
            primitive=[0, 1 if val > 0 else -1],
            precision=0,
        ),
        signed_cycle_nonzero_source=signed,
        first_failure_multipliers=dict(ternary=q3, quinary=q5),
    )
    return out
