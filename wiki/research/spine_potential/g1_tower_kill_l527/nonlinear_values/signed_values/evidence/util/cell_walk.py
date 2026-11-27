"""Adversarial shallow-cell tests of signed full-block transport credit."""

from __future__ import annotations

import json
import math
import time
from fractions import Fraction

from .envelope import rootfree_min
from .shared import BASE, common as c, sections as b


def optimized(K, f, L, M, counts):
    finite = {n: v for n, v in f.items() if n <= M}
    basis, _ = b.evaluate_kernel(K, finite, L, M)
    if not len(basis) == 2:
        raise AssertionError('exact mathematical obligation failed')
    sat = c.odd_saturation(basis)
    g = math.gcd(*(x for row in sat for x in row))
    prim = [[x // g for x in row] for row in sat]
    if not (prim[0][0] == 1 and prim[1][0] == 0):
        raise AssertionError('exact mathematical obligation failed')
    mod = prim[1][1]
    nu = mod.bit_length() - 1
    if not 1 << nu == mod:
        raise AssertionError('exact mathematical obligation failed')
    length, v = rootfree_min(-prim[0][1], nu)
    odd = c.odd_part(abs(basis[0][0] * basis[1][1]))
    pair = [odd * g * x for x in v]
    T = M + 1 + c.sigma_two(counts, M - L)
    q = Fraction(1 << T, g * length)
    if not (c.in_lattice(pair, basis) and c.integer_root_free(*pair)):
        raise AssertionError('exact mathematical obligation failed')
    return {'basis': basis, 'T': T, 'q': q, 'vector': pair}


def run(s, choice):
    began = time.monotonic()
    bits, blocks = b.density_blocks(30)
    item = blocks[s - 1]
    count, remainder = divmod(2 * item['burst'], 6)
    filler = []
    for j in range(count):
        filler.extend([1, 1, 0, 1, 1, 0] if choice >> j & 1 else [1, 0, 1, 0, 1, 0])
    filler.extend([1, 0] * (remainder // 2))
    replacement = [1] * item['depth'] + [0] + filler
    tape = bits[: item['time_start']] + replacement + bits[item['time_end'] :]
    f, _ = c.series_from_parities(tape)
    M, end = (item['odd_start'], item['odd_start'] + item['depth'] + sum(filler))
    L = (M + 9) // 3
    counts = c.even_counts(f, end + 1)
    K = b.full_kernel(f, L, M)
    old = optimized(K, f, L, M, counts)
    initial_q = old['q']
    rows = []
    while M < end:
        nextL = (M + 10) // 3
        operations = ([('degree', nextL, M)] if nextL > L else []) + [
            ('window', nextL, M + 1)
        ]
        for kind, newL, newM in operations:
            if kind == 'degree':
                K = b.full_kernel(f, newL, newM)
            else:
                K, _ = b.increase_window(K, f, L, M)
            new = optimized(K, f, newL, newM, counts)
            scaled = [(3 if kind == 'degree' else 1) * x for x in old['vector']]
            k = b.minimal_multiplier(scaled, new['basis'])
            moved = [k * x for x in scaled]
            if not c.in_lattice(moved, new['basis']):
                raise AssertionError('exact mathematical obligation failed')
            credit = new['T'] - old['T'] - c.v2(k)
            carried = old['q'] * Fraction(2) ** credit
            if not new['q'] >= carried:
                raise AssertionError('exact mathematical obligation failed')
            rows.append(
                {
                    'kind': kind,
                    'L': newL,
                    'M': newM,
                    'T': new['T'],
                    'credit': credit,
                    'renewal_bits': math.log2(new['q'] / carried),
                    'vector': new['vector'],
                    'basis': new['basis'],
                    'k': k,
                }
            )
            old, L, M = (new, newL, newM)
    saved = json.loads((BASE / f'assets/shallow_cells_{s}.json').read_text())
    expected = next((r for r in saved['rows'] if r['choice'] == choice))
    if not (old['basis'] == expected['basis'] and old['T'] == expected['T']):
        raise AssertionError('exact mathematical obligation failed')
    result = {
        'block': s,
        'choice': choice,
        'operations': len(rows),
        'credit': sum((r['credit'] for r in rows)),
        'renewal_bits': sum((r['renewal_bits'] for r in rows)),
        'gain_bits': math.log2(old['q'] / initial_q),
        'seconds': time.monotonic() - began,
        'rows': rows,
    }
    return result
