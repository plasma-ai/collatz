"""Signed transport on every repeated bounded-run six-bit shallow cell."""

from __future__ import annotations

import math
import time
from fractions import Fraction

from .cell_walk import optimized
from .shared import common as c, sections as b


def attempt(s, codes):
    began = time.monotonic()
    bits, blocks = b.density_blocks(30)
    item = blocks[s - 1]
    count, remainder = divmod(2 * item['burst'], 6)
    codes = [codes[j % len(codes)] for j in range(count)]
    cells = [[code >> 4 - k & 1 for k in range(5)] + [0] for code in codes]
    filler = [x for cell in cells for x in cell] + [1, 0] * (remainder // 2)
    replacement = [1] * item['depth'] + [0] + filler
    tape = bits[: item['time_start']] + replacement + bits[item['time_end'] :]
    f, _ = c.series_from_parities(tape)
    M, end = (item['odd_start'], item['odd_start'] + item['depth'] + sum(filler))
    L = (M + 9) // 3
    counts = c.even_counts(f, end + 1)
    K = b.full_kernel(f, L, M)
    rows = []
    newL, newM = (L, M)
    try:
        old = optimized(K, f, L, M, counts)
        initial = old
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
                        'q': str(new['q']),
                        'vector': new['vector'],
                        'basis': new['basis'],
                        'multiplier': k,
                    }
                )
                old, L, M = (new, newL, newM)
        result = {
            'block': s,
            'codes': codes,
            'operations': len(rows),
            'credit': sum((r['credit'] for r in rows)),
            'renewal_bits': sum((r['renewal_bits'] for r in rows)),
            'gain_bits': math.log2(old['q'] / initial['q']),
            'initial': initial,
            'final': old,
            'rows': rows,
        }
    except AssertionError as err:
        basis, _ = b.evaluate_kernel(
            K, {n: v for n, v in f.items() if n <= newM}, newL, newM
        )
        result = {
            'block': s,
            'codes': codes,
            'failure': str(err),
            'failed_L': newL,
            'failed_M': newM,
            'image': basis,
            'operations': len(rows),
            'rows': rows,
        }
    result['seconds'] = time.monotonic() - began
    return result
