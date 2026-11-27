"""Exact saturated contact updates with paid coefficient and character costs.

No asymptotic assertion is encoded. Every contact update retains a full
unimodular complement, and every reduction is on both weighted polynomials.
"""

from checks import require
import argparse
import json
from math import log2
from pathlib import Path
from flint import fmpz_mat
from source import check, conv, orbit_source, pair_record, reset_source, v2


def norm(a):
    return max(
        (sum((abs(int(a[i, j])) for j in range(a.ncols()))) for i in range(a.nrows()))
    )


def vp(a, p=3):
    a = abs(int(a))
    if not a:
        return 10**9
    k = 0
    while a % p == 0:
        a //= p
        k += 1
    return k


def graph(K, c, D):
    w = [2**i * 3 ** (D - i) for i in range(D + 1)]
    return fmpz_mat(
        [
            [int(K[k, i]) * w[i] for i in range(D + 1)]
            + [
                a * w[i]
                for i, a in enumerate(
                    conv([int(K[k, j]) for j in range(D + 1)], c, D + 1)
                )
            ]
            for k in range(K.nrows())
        ]
    )


def run(kind, h, D, ratio=19):
    L = ratio * D // 10 + 1
    c = (
        reset_source('ramp', h, 1, L + 2 * D + 100)
        if kind == 'ramp'
        else orbit_source(27, L + 2 * D + 100)[2:]
    )
    d = 1 if kind == 'ramp' else 2
    K = fmpz_mat(D + 1, D + 1)
    for j in range(D + 1):
        K[j, j] = 1
    stages = []
    graph0 = graph(K, c, D)
    _, R = graph0.lll(transform=True)
    check(abs(int(R.det())) == 1, 'initial graph reduction')
    K = R * K
    for k in range(D + 1, L):
        discrepancy = K * fmpz_mat([[c[k - j]] for j in range(D + 1)])
        if any(discrepancy):
            H, U = discrepancy.hnf(transform=True)
            check(
                U * discrepancy == H and abs(int(U.det())) == 1,
                'exact unimodular contact update',
            )
            active = [i for i in range(H.nrows()) if H[i, 0]]
            check(len(active) == 1, 'one independent added equation')
            dead = active[0]
            Ku = U * K
            newK = fmpz_mat(
                [
                    [int(Ku[i, j]) for j in range(D + 1)]
                    for i in range(Ku.nrows())
                    if i != dead
                ]
            )
            inverse = U.inv()
            check(all((x.denominator == 1 for x in inverse)), 'integral inverse update')
            pivot = abs(int(H[dead, 0]))
            stage = dict(
                contact=k + 1,
                gcd=str(pivot),
                gcd_v2=v2(pivot),
                gcd_odd_part=str(pivot >> v2(pivot)),
                gcd_bits=pivot.bit_length(),
                gcd_v3=vp(H[dead, 0]),
                update_bits=norm(U).bit_length(),
                inverse_bits=norm(inverse).bit_length(),
            )
        else:
            newK = K
            stage = dict(contact=k + 1, redundant=True, update_bits=1, inverse_bits=1)
        G = graph(newK, c, D)
        Greduced, R = G.lll(transform=True)
        check(
            R * G == Greduced and abs(int(R.det())) == 1,
            'full graph reduction retains integer kernel',
        )
        K = R * newK
        records = [
            pair_record([int(K[i, j]) for j in range(D + 1)], c, D, k + 1, d)
            for i in range(K.nrows())
        ]
        if kind == 'seed27':
            for rec in records:
                if rec['zero_image']:
                    continue
                value = 7 * rec['image'][0] + rec['image'][1]
                check(
                    v2(value) >= rec['V'],
                    'every incremental row at the same bank seven',
                )
                if vp(rec['image'][1]) < vp(rec['image'][0]):
                    check(value != 0, 'prime-three escape retains the actual bank')
        nonzero = sorted(
            (r for r in records if not r['zero_image']), key=lambda r: -r['paid_margin']
        )
        selected = []
        for rec in nonzero:
            if (
                not selected
                or rec['image'][0] * selected[0]['image'][1]
                != rec['image'][1] * selected[0]['image'][0]
            ):
                selected.append(rec)
            if len(selected) == 2:
                break
        chars = [r for r in nonzero if vp(r['image'][1]) < vp(r['image'][0])]
        stage.update(
            rank=K.nrows(),
            reduce_bits=norm(R).bit_length(),
            max_coefficient_bits=max((abs(int(x)).bit_length() for x in K)),
            evaluated_rank=len(selected),
            pair_margin=min((r['paid_margin'] for r in selected), default=None)
            if len(selected) == 2
            else None,
            character_margin=max((r['paid_margin'] for r in chars), default=None),
            max_graph_bits=max(
                (
                    sum(
                        (abs(int(Greduced[i, j])) for j in range(Greduced.ncols()))
                    ).bit_length()
                    for i in range(Greduced.nrows())
                )
            ),
        )
        stages.append(stage)
    M = fmpz_mat([[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)])
    check(not any(K * M.transpose()), 'final exact contact')
    H = M.transpose().hnf()
    expected = sum(
        (not any((H[i, j] for j in range(H.ncols()))) for i in range(H.nrows()))
    )
    check(expected == K.nrows(), 'correct full source dimension')
    result = dict(
        kind=kind,
        h=h,
        D=D,
        L=L,
        stages=stages,
        rows=selected,
        character_row=max(chars, key=lambda r: r['paid_margin']) if chars else None,
    )
    result['summary'] = dict(
        kind=kind,
        h=h,
        D=D,
        L=L,
        max_update_bits=max((s['update_bits'] for s in stages)),
        max_inverse_bits=max((s['inverse_bits'] for s in stages)),
        sum_update_bits=sum((s['update_bits'] for s in stages)),
        max_reduce_bits=max((s['reduce_bits'] for s in stages)),
        odd_pivots=sum((s.get('gcd_odd_part', '1') != '1' for s in stages)),
        final=stages[-1],
    )
    return result
