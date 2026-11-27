"""Finite exact signed rotation-stencil search; no floating point decisions."""

import json
from itertools import product
from math import gcd, lcm
from pathlib import Path

from sympy import Matrix

from . import literal as C
from . import potentials as P

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def search(w, shifts, cap=6, m=3, offset=1):
    n = len(w)
    V = Matrix(
        [[1 << sum(w[(i + j) % n] for j in range(h)) for h in shifts] for i in range(n)]
    )
    basis = V.T.rref()[1]
    if len(basis) < len(shifts):
        return dict(source=w, shifts=shifts, singular=True, rank=len(basis))
    inv = V[list(basis), :].inv()
    transform = V * inv
    den = lcm(*(int(v.q) for v in transform))
    rows = [[int(v * den) for v in transform.row(i)] for i in range(n)]
    odd = den
    v2 = 0
    while odd % 2 == 0:
        odd //= 2
        v2 += 1
    check = sorted(range(n), key=lambda i: (i in basis, -sum(v != 0 for v in rows[i])))
    D = C.det(w, m)
    G = gcd(D, C.carry(w, m))
    M = max(C.cycle(w, m, offset))
    counts = dict(
        assignments=0,
        power_vectors=0,
        literal=0,
        changed=0,
        positive_mixture=0,
        full_G=0,
        strict_height=0,
        joint=0,
        safe_denominator_joint=0,
    )
    witnesses = []
    seen = set()
    for differences in product(range(-cap, cap + 1), repeat=len(shifts) - 1):
        es = (0,) + differences
        if max(es) - min(es) > cap:
            continue
        counts['assignments'] += 1
        values = [1 << (e + cap) for e in es]
        r = [0] * n
        okay = True
        for i in check:
            num = sum(c * v for c, v in zip(rows[i], values))
            if num <= 0 or num % odd:
                okay = False
                break
            power = num // odd
            if power & (power - 1):
                okay = False
                break
            r[i] = power.bit_length() - 1 - v2
        if not okay or max(r) - min(r) > cap:
            continue
        lo = min(r)
        r = tuple(z - lo for z in r)
        if r in seen:
            continue
        seen.add(r)
        counts['power_vectors'] += 1
        t = P.word(w, r)
        if min(t) < 1:
            continue
        counts['literal'] += 1
        coeff = inv * Matrix([1 << r[i] for i in basis])
        C.need(V * coeff == Matrix([1 << z for z in r]), 'exact stencil reconstruction')
        if sum(z != 0 for z in coeff) < 2:
            continue
        counts['changed'] += 1
        counts['positive_mixture'] += all(z >= 0 for z in coeff)
        ys = C.cycle(t, m, offset)
        full = C.carry(t, m) % G == 0
        ht = max(ys) < M
        counts['full_G'] += full
        counts['strict_height'] += ht
        counts['joint'] += full and ht
        safe = all(gcd(int(z.q), D) == 1 for z in coeff)
        if safe:
            C.need(
                full, 'coprime stencil denominator preserves entire source conductor'
            )
        counts['safe_denominator_joint'] += safe and ht
        if full and ht and len(witnesses) < 3:
            witnesses.append(
                dict(
                    coefficients=[str(z) for z in coeff],
                    safe_denominator=safe,
                    record=P.record(w, r, m, offset),
                )
            )
    result = dict(
        source=w,
        shifts=shifts,
        cap=cap,
        m=m,
        offset=offset,
        counts=counts,
        basis=basis,
        witnesses=witnesses,
    )
    print('stencil', n, shifts, 'native', m, offset, counts, flush=True)
    return result


def main():
    sources = [
        ((1, 1, 3, 1, 1, 2, 1, 3), 3, 1),
        ((1, 2, 1, 2, 1, 2, 2, 2), 3, 1),
        ((1,) * 12 + (2, 3, 7), 3, 1),
        ((1, 1, 3), 3, 1),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1),
        ((1, 1, 5), 5, 1),
        ((1, 3, 3), 5, 1),
        ((1, 2, 1, 2, 1, 3), 3, 59),
    ]
    guard = json.loads((ASSETS / 'guard_witness.json').read_text())
    sources.append(
        (tuple(guard['expanded_dictionary_repair']['witness']['source']), 3, 1)
    )
    assets = json.loads((ASSETS / 'paired_sources.json').read_text())
    for obj in assets:
        sources.append((sum(((1,) * s + (2, 2) for s in obj['s']), ()), 3, 1))
    out = []
    for w, m, b in sources:
        shifts = tuple(range(min(5, len(w))))
        out.append(search(w, shifts, m=m, offset=b))
    w = sources[-3][0]
    C.need(len(w) == 58, 'guard selection')
    for shifts in [(0, 1, 26, 56), (0, 1, 29, 30), (0, 26, 29, 56)]:
        out.append(search(w, shifts, cap=4))

    return out
