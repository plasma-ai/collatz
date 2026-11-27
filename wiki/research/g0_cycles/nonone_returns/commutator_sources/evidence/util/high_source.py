"""Guarded high-minimum complete-source test of the extra-shift repair.

Atoms have fixed paired words. Exact greedy balancing preserves total
(K,A)=(381074,603988), while simultaneous multiplicity changes inside the
506-row atom supply an actual guarded seed in its smaller calibration.
No phase list of large integers is stored: two antipodal paths stream
through the complete source under the memory ceiling.
"""

from __future__ import annotations

from bisect import bisect_right
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import time

from .arithmetic import rho, word, need

HERE = Path(__file__).resolve().parents[1] / 'output'
TEMPLATE = (
    '220202222202112222020222220020222211202222022220220002220222112220222220220020222'
    '0222022222022020202202222202202202222110022221120222220202202220022'
)
WORDS = {'A': word(map(int, TEMPLATE)), '0': [2, 2], '2': [1, 1, 2, 2]}
AFFINE = {key: (len(w), sum(w), rho(w), 3 ** len(w)) for key, w in WORDS.items()}


def certify_order(order):
    """Check a retained atom order without relying on random regeneration."""
    need(
        {key: order.count(key) for key in ('A', '0', '2')}
        == {'A': 752, '0': 41, '2': 120},
        'exact atom counts',
    )
    U = V = 1
    for key in order:
        _, a, _, v = AFFINE[key]
        U <<= a
        V *= v
        need(
            81 * U >= 64 * V and 9 * U <= 16 * V,
            'every retained atom prefix lies in the multiplier strip',
        )
    w = []
    offsets = [0]
    for key in order:
        w.extend(WORDS[key])
        offsets.append(len(w))
    K, A = len(w), sum(w)
    need((K, A) == (381074, 603988) and gcd(K, A) == 2, 'full counts')
    need(w[: K // 2] != w[K // 2 :], 'primitive word: the only possible repeat is two')
    need(U == 1 << A and V == 3**K and U > V, 'full positive multiplier ratio')
    # All states inside an A atom are at least min(P_A) times its boundary.
    # Single 0 and 2 atoms need the additional 9/16 floor.
    P = F(1)
    lo = P
    reciprocals = F(0)
    for e in WORDS['A']:
        reciprocals += 1 / P
        P *= F(3, 1 << e)
        lo = min(lo, P)
    atom_min = F(9, 16) * min(lo, F(9, 16))
    inverse_sum_lower = F(64, 81) * 752 * reciprocals
    lower = atom_min * inverse_sum_lower * V / (3 * (U - V))
    need(
        2 * lower > K * (K - 1), 'uniform all-phase minimum above extra-shift boundary'
    )
    return list(order), offsets, w, U, V, lower


def interval_affine(start, length, order, offsets, w):
    K = len(w)
    R = A = done = 0
    while done < length:
        pos = (start + done) % K
        atom = bisect_right(offsets, pos) - 1
        take = min(offsets[atom + 1] - pos, length - done)
        key = order[atom]
        if pos == offsets[atom] and take == len(WORDS[key]):
            ell, a, r, v = AFFINE[key]
        else:
            segment = w[pos : pos + take]
            ell, a, r, v = take, sum(segment), rho(segment), 3**take
        R = v * R + (r << A)
        A += a
        done += ell
    return A, R


def full_replay(record, name):
    started = time.monotonic()
    need(record['template'] == TEMPLATE, 'retained full template')
    order, offsets, w, Ufull, Vfull, height_bound = certify_order(record['atom_order'])
    K, A = len(w), sum(w)
    k, a = K // 2, A // 2
    window = sum(w[:k])
    cut = 0
    while window != a:
        window += w[(cut + k) % K] - w[cut]
        cut += 1
        need(cut < K, 'balanced cut')
    aa, ra = interval_affine(cut, k, order, offsets, w)
    ab, rb = interval_affine(cut + k, k, order, offsets, w)
    need(aa == ab == a, 'actual half counts')
    u, v = 1 << a, 3**k
    D = Ufull - Vfull
    X0 = X = v * ra + u * rb
    Y0 = Y = v * rb + u * ra
    smallest, largest = min(X, Y), max(X, Y)
    d = 0
    event = None
    reversals = []
    max_debt = 0
    for j in range(k):
        e, b = w[(cut + j) % K], w[(cut + k + j) % K]
        nd = d + e - b
        if d == 0 and nd != 0:
            orientation = 0 if nd > 0 else 1
            L = Y - X if orientation == 0 else X - Y
            event = dict(start=j, orientation=orientation, L0=L, seed=None)
        orientation = event['orientation'] if event else 0
        if event:
            z = abs(d)
            L = Y - (X << z) if orientation == 0 else X - (Y << z)
        TX, TY = 3 * X + D, 3 * Y + D
        need(TX % (1 << e) == 0 and (TX >> e) % 2 == 1, 'native left phase')
        need(TY % (1 << b) == 0 and (TY >> b) % 2 == 1, 'native right phase')
        NX, NY = TX >> e, TY >> b
        if event:
            zn = abs(nd)
            Ln = NY - (NX << zn) if orientation == 0 else NX - (NY << zn)
            if L > 0 > Ln:
                event['seed'] = dict(cut=j, d=z, numerator=L)
            if nd == 0:
                if event['L0'] > 0 > Ln:
                    entry = event['seed']
                    need(
                        entry is not None and z == 1,
                        'actual complete reversing excursion',
                    )
                    M = -L
                    seed_ok = entry['d'] >= 3 and entry['numerator'] >= D
                    reversals.append(
                        dict(
                            start=(cut + event['start'] + orientation * k) % K,
                            length=j + 1 - event['start'],
                            seed_cut=(cut + entry['cut'] + orientation * k) % K,
                            seed_debt=entry['d'],
                            seed_value=float(F(entry['numerator'], D)),
                            seed_ge1=seed_ok,
                            M_value=float(F(M, D)),
                            M_ge5=M >= 5 * D,
                            final_cut=(cut + j + orientation * k) % K,
                        )
                    )
                event = None
        X, Y, d = NX, NY, nd
        smallest, largest = min(smallest, X, Y), max(largest, X, Y)
        max_debt = max(max_debt, abs(d))
    need(X == Y0 and Y == X0 and d == 0, 'complete ordinary-forcing rational closure')
    need(smallest * 2 > D * K * (K - 1), 'actual minimum above extra-shift boundary')
    good = [r for r in reversals if r['seed_ge1'] and r['M_ge5']]
    if name == 'high_source':
        need(len(reversals) == 59 and len(good) == 1, 'full guarded excursion census')
    elif name == 'failed_guard_source':
        need(
            len(reversals) == 11 and not any(r['seed_ge1'] for r in reversals),
            'retained failure of the real seed guard',
        )
    out = dict(
        template=TEMPLATE,
        atom_order=''.join(order),
        K=K,
        A=A,
        primitive=True,
        balanced_cut=cut,
        min_floor=smallest // D,
        proved_min_lower_floor=height_bound.numerator // height_bound.denominator,
        height_boundary=K * (K - 1) // 2,
        native_spread=float(F(largest, smallest)),
        max_debt=max_debt,
        reversing_excursions=len(reversals),
        seeded=sum(r['seed_ge1'] for r in reversals),
        guarded_M_ge5=len(good),
        good=good[:30],
        reversals=reversals,
        seconds=time.monotonic() - started,
    )
    (HERE / f'full_phases_{name}.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        json.dumps(
            {
                k: v
                for k, v in out.items()
                if k not in ('atom_order', 'template', 'reversals')
            }
        ),
        flush=True,
    )
