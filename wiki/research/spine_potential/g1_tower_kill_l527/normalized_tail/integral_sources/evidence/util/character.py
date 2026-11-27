"""Prime-three source escape: exact ranks and bounded-coefficient control.

Escape without a paid size bound is not a same-integer contradiction.
"""

from checks import require
from fractions import Fraction
import argparse
import json
from math import gcd
from pathlib import Path
from flint import fmpz_mat
from source import check, kernel, orbit_source, pair_record, reset_source, v2


def modrank(rows, p=3):
    if not rows:
        return 0
    a = [[int(x) % p for x in r] for r in rows]
    rank = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = (a[pivot], a[rank])
        inv = pow(a[rank][j], -1, p)
        a[rank] = [x * inv % p for x in a[rank]]
        for i in range(rank + 1, len(a)):
            mult = a[i][j]
            if mult:
                a[i] = [(x - mult * y) % p for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank


def bounded_control(count):
    c = [1]
    carry = 2
    for _ in range(1, count):
        bit = carry % 2
        c.append(bit)
        carry = (3 * carry + bit) // 2
    return c


def periodic_control(count):
    return [2 ** (2 * (i // 3) + i % 3) if i % 3 != 2 else 0 for i in range(count)]


def rank_record(c, D, L):
    rows = [[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)]
    character = [c[D - j] for j in range(D + 1)]
    rank = modrank(rows)
    augmented = modrank(rows + [character])
    H, U = fmpz_mat(rows).transpose().hnf(transform=True)
    kk = [
        [int(U[i, j]) for j in range(D + 1)]
        for i in range(D + 1)
        if not any((H[i, j] for j in range(H.ncols())))
    ]
    vals = [sum((x * y for x, y in zip(b, character))) for b in kk]
    chi = gcd(*vals)
    check(
        rank < len(rows) or (chi % 3 != 0) == (augmented > rank),
        'exact integral lift of prime-three character',
    )
    return dict(
        D=D,
        L=L,
        constraints=len(rows),
        rank_mod3=rank,
        augmented_mod3=augmented,
        integer_rank=len(kk),
        character_primitive_mod3=bool(chi % 3),
    )


def torsion(c, D, L):
    M = fmpz_mat([[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)])
    H = M.transpose().hnf()
    rr = [
        [int(H[i, j]) for j in range(H.ncols())]
        for i in range(H.nrows())
        if any((H[i, j] for j in range(H.ncols())))
    ]
    if len(rr) != M.nrows():
        return None
    determinant = abs(int(fmpz_mat(rr).det()))
    return determinant >> v2(determinant)


def run(maxD):
    out = {'ramp': [], 'bounded': [], 'periodic': {}}
    for kind in ('ramp', 'bounded'):
        for D in range(4, maxD + 1):
            L = 19 * D // 10 + 1
            c = (
                reset_source('ramp', 4, 1, L + 2 * D + 100)
                if kind == 'ramp'
                else bounded_control(L + 2 * D + 100)
            )
            rec = rank_record(c, D, L)
            if D in (20, 32, 48, 80, 128):
                K, _ = kernel(c, D, L)
                paid = [pair_record(b, c, D, L, 1) for b in K]
                chars = [r for r in paid if not r['zero_image'] and r['A'][D] % 3]
                rec['unit_character_margin'] = max(
                    (r['paid_margin'] for r in chars), default=None
                )
                if kind == 'bounded':
                    for r in paid:
                        if r['zero_image']:
                            continue
                        value = sum(r['image'])
                        check(
                            v2(value) >= r['V'],
                            'bounded control has the one positive integer bank M=1',
                        )
                        if value:
                            check(
                                Fraction(2) ** r['V'] * int(r['gcd'])
                                <= int(r['raw_cost']),
                                'nonzero control form pays its height',
                            )
                    rec['exact_root_rows'] = sum(
                        (not r['zero_image'] and (not sum(r['image'])) for r in paid)
                    )
            out[kind].append(rec)
    c = periodic_control(100)
    bank = 7 * pow(5, -1, 2**13) % 2**13
    seed = 4 * bank - 1
    check(
        orbit_source(seed, 30)[2:10] == c[:8],
        'periodic matrix is realized by one positive integer prefix',
    )
    out['periodic'] = dict(
        record=rank_record(c, 4, 8),
        odd_cokernel=torsion(c, 4, 8),
        matrix=[[c[k - j] for j in range(5)] for k in range(5, 8)],
        positive_prefix_seed=seed,
        positive_prefix_bank=bank,
        depth=2,
        source_prefix=c[:8],
    )
    out['ramp_odd_torsion'] = [
        dict(
            D=D,
            odd_cokernel=str(
                torsion(reset_source('ramp', 4, 1, 4 * D + 100), D, 19 * D // 10 + 1)
            ),
        )
        for D in range(4, maxD + 1)
    ]
    return out
