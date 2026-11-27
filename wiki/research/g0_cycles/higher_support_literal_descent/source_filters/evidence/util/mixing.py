"""Exact positive polynomial mixtures of actual source rotations."""

import json
from math import gcd
from pathlib import Path

from sympy import Matrix

from . import literal as C
from . import potentials as P

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def krylov(w):
    n = len(w)
    return Matrix(
        [
            [1 << sum(w[(i + j) % n] for j in range(h)) for h in range(n)]
            for i in range(n)
        ]
    )


def strip(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def coefficients(w, t):
    V = krylov(w)
    if V.det() == 0:
        return dict(singular=True, rank=V.rank())
    r = P.potential(w, t)
    c = V.inv() * Matrix([1 << a for a in r])
    return dict(
        potential=r,
        coefficients=[str(z) for z in c],
        positive=all(z >= 0 for z in c),
        support=sum(z != 0 for z in c),
        ring23=all(strip(int(z.q), (2, 3)) == 1 for z in c),
    )


def cell(w, m=3, offset=1):
    V = krylov(w)
    if V.det() == 0:
        return dict(source=w, singular=True, rank=V.rank())
    inv = V.inv()
    xs = C.cycle(w, m, offset)
    D = C.det(w, m)
    G = gcd(D, C.carry(w, m))
    counts = dict(
        total=0, nonnegative=0, nontrivial=0, native_ring=0, whole_G=0, literal_height=0
    )
    sample = None
    for t in C.compositions(len(w), sum(w)):
        counts['total'] += 1
        r = P.potential(w, t)
        c = inv * Matrix([1 << a for a in r])
        if not all(z >= 0 for z in c):
            continue
        counts['nonnegative'] += 1
        if sum(z != 0 for z in c) < 2:
            continue
        counts['nontrivial'] += 1
        ys = C.cycle(t, m, offset)
        C.need(
            max(ys) < max(xs) and min(ys) > min(xs),
            'strict positive mixing bounds at primitive distinct phases',
        )
        counts['literal_height'] += 1
        full = C.carry(t, m) % G == 0
        counts['whole_G'] += full
        ring = all(strip(int(z.q), (2, m)) == 1 for z in c)
        counts['native_ring'] += ring
        if ring:
            C.need(full, 'native ring mixture retains whole G')
        if sample is None or ring:
            sample = dict(
                target=t,
                coefficients=[str(z) for z in c],
                native_ring=ring,
                whole_G=full,
                source_max=str(max(xs)),
                target_max=str(max(ys)),
            )
    print('cell', w, m, offset, counts, flush=True)
    return dict(
        source=w,
        m=m,
        offset=offset,
        determinant=str(V.det()),
        counts=counts,
        sample=sample,
    )


def main():
    out = dict(cells=[], retained=[])
    for w, m, b in [
        ((1, 1, 3, 1, 1, 2, 1, 3), 3, 1),
        ((1, 2, 1, 2, 1, 2, 2, 2), 3, 1),
        ((1, 2, 1, 2, 1, 3), 3, 1),
        ((1, 2), 3, -1),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1),
        ((1, 1, 5), 5, 1),
        ((1, 3, 3), 5, 1),
        ((1, 4), 5, 1),
        ((1, 2, 1, 2, 1, 3), 3, 59),
    ]:
        out['cells'].append(cell(w, m, b))
    pairs = [((1,) * 12 + (2, 3, 7), (1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5))]
    guard = json.loads((ASSETS / 'guard_witness.json').read_text())
    rec = guard['expanded_dictionary_repair']['witness']
    pairs.append((tuple(rec['source']), tuple(rec['target'])))
    for w, t in pairs:
        rec = coefficients(w, t)
        rec.update(source=w, target=t)
        out['retained'].append(rec)
        print(
            'retained',
            len(w),
            {
                k: v
                for k, v in rec.items()
                if k not in ('source', 'target', 'coefficients', 'potential')
            },
            flush=True,
        )

    return out
