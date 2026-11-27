"""First test: order-aligned mod-3 root removal without degree doubling."""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

from . import renewal as r

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
a, n, c, flint = r.a, r.n, r.c, r.flint


def ev(poly, x):
    return sum(v * x**k for k, v in enumerate(poly))


def construct(f, L, M, D, p=3, e=1, bank=None):
    data = a.setup(f, L, M, D, p, e)
    certs = [s for s in data['certificates'] if not s['order_is_lower_bound']]
    # Actual-root polynomials may have order >=2048 and are retained only
    # as rejected controls, never used as nonzero exact-order inputs.
    removed = len(data['certificates']) - len(certs)
    byroot = []
    for x in range(3):
        eligible = [s for s in certs if ev(s['primitive'], x) % 3]
        if not eligible:
            return {
                'L': L,
                'M': M,
                'D': D,
                'missing_residue': x,
                'actual_zero_rows': removed,
            }
        byroot.append(max(eligible, key=lambda s: Q(s['gain'])))
    chosen = []
    for s in byroot:
        if s not in chosen:
            chosen.append(s)
    K = max(s['order'] for s in chosen)
    Qclear = math.lcm(*(s['content'] for s in chosen))
    scales = [Qclear // s['content'] * 2 ** (K - s['order']) for s in chosen]
    prims = [[2 ** (K - s['order']) * v for v in s['primitive']] for s in chosen]
    choices = []
    for coeff in itertools.product([-1, 0, 1], repeat=len(chosen)):
        H = [
            sum(
                coeff[i] * (prims[i][k] if k < len(prims[i]) else 0)
                for i in range(len(chosen))
            )
            for k in range(D + 1)
        ]
        if any(ev(H, x) % 3 == 0 for x in range(3)):
            continue
        lift = [
            sum(coeff[i] * scales[i] * chosen[i]['lift'][k] for i in range(len(chosen)))
            for k in range(D * (L + 1))
        ]
        s = r.stat_for([Q(x) for x in lift], data)
        r.check(s is not None and s['rootfree'], 'mod-3 construction root-free')
        # Compare the literal rational full norm with the proved harmonic bound.
        weights = [Q(x) for x in s['weights']]
        gain = Q(2 ** s['order'] * s['content']) / sum(weights)
        harmonic = 1 / sum(1 / Q(chosen[i]['gain']) for i, cc in enumerate(coeff) if cc)
        r.check(gain >= harmonic, 'all content and clearing costs in harmonic bound')
        r.check(gain >= min(Q(t['gain']) for t in chosen) / 3, 'three-direction bound')
        r.check(
            all(ev(s['primitive'], x) % 3 for x in range(3)), 'primitive residue guards'
        )
        if bank is not None:
            val = abs(ev(s['primitive'], bank))
            r.check(
                val > 0 and val % 2 ** s['order'] == 0,
                'actual bank nonzero and divisible',
            )
            r.check(
                2 ** s['order'] * s['content'] <= r.bound(weights, bank),
                'graded actual bank ceiling',
            )
            r.check(s['excluded'] < bank, 'bank retained')
        choices.append({'coefficients': coeff, 'gain': str(gain), 'certificate': s})
    r.check(bool(choices), 'three coordinate hyperplanes do not cover F3 space')
    best = max(choices, key=lambda t: t['certificate']['excluded'])
    old = r.choose(data)
    return {
        'L': L,
        'M': M,
        'D': D,
        'p': p,
        'e': e,
        'bank': bank,
        'actual_zero_rows': removed,
        'inputs': chosen,
        'cover_gain': str(min(Q(s['gain']) for s in byroot)),
        'old_excluded': None if old is None else old['excluded'],
        'new_excluded': best['certificate']['excluded'],
        'best': best,
    }


def main():
    rows = []
    for name in ['tm', 'shallow']:
        for L in [10, 15, 20, 25, 30, 35, 40]:
            row = construct(c.word(4096, name), L, 3 * L - 3, 3)
            row['name'] = name
            rows.append(row)
            print(
                name,
                L,
                row.get('old_excluded'),
                row.get('new_excluded'),
                row.get('missing_residue'),
                flush=True,
            )
    for p, e, x0 in [
        (3, 1, 1),
        (3, 1, 6),
        (3, 1, 27),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 7),
        (5, -1, 1),
    ]:
        f = n.orbit_f(x0, p, e, 4096)
        bank = (p - 2) * x0 + e
        row = construct(f, 6, 15, 3, p, e, bank)
        row['name'] = f'control_{p}_{e}_{x0}'
        rows.append(row)
        print(
            row['name'],
            row.get('old_excluded'),
            row.get('new_excluded'),
            row.get('missing_residue'),
            flush=True,
        )
    (HERE / 'residue_cover.json').write_text(
        json.dumps({'rows': rows, 'checks': r.COUNT}, indent=1) + '\n'
    )
    print('PASS', r.COUNT, flush=True)


if __name__ == '__main__':
    main()
