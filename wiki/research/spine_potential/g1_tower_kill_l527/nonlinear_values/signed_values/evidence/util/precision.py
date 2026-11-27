"""Retain verified word-dependent surplus, with the actual full image cost."""

from __future__ import annotations

import math
from fractions import Fraction

from .envelope import count, rootfree_min
from .shared import common as c, sections as b


def inspect(basis, alpha, precision):
    sat = c.odd_saturation(basis)
    g = math.gcd(*(x for row in sat for x in row))
    if not (g == 1 and sat[0][0] == 1 and (sat[1][0] == 0)):
        raise AssertionError('exact mathematical obligation failed')
    nu = c.v2(sat[1][1])
    if not (sat[1][1] == 1 << nu and nu < precision):
        raise AssertionError('exact mathematical obligation failed')
    if not (sat[0][1] + alpha) % (1 << nu) == 0:
        raise AssertionError('exact mathematical obligation failed')
    vals = [(a * alpha + bb) % (1 << precision) for a, bb in basis]
    if not all(vals):
        raise AssertionError('increase the finite-prefix precision for this test')
    common_order = min((c.v2(x) for x in vals))
    if not common_order == nu:
        raise AssertionError('exact mathematical obligation failed')
    return nu


def run(item):
    bits, blocks = b.density_blocks(30)
    block = blocks[item['block'] - 1]
    _, rem = divmod(2 * block['burst'], 6)
    filler = [
        x for code in item['codes'] for x in [code >> 4 - k & 1 for k in range(5)] + [0]
    ]
    filler += [1, 0] * (rem // 2)
    tape = (
        bits[: block['time_start']]
        + [1] * block['depth']
        + [0]
        + filler
        + bits[block['time_end'] :]
    )
    precision = 1000
    if not len(tape) >= precision:
        raise AssertionError('exact mathematical obligation failed')
    f, _ = c.series_from_parities(tape)
    alpha = c.alpha_mod(f, precision)
    old = item['initial']
    record = inspect(old['basis'], alpha, precision)
    norm, v = rootfree_min(alpha, record)
    odd = c.odd_part(old['basis'][0][0] * old['basis'][1][1])
    pair = [odd * x for x in v]
    if not c.in_lattice(pair, old['basis']):
        raise AssertionError('exact mathematical obligation failed')
    oldq = initial = Fraction(1 << record, norm)
    initial_order = record
    output = []
    raw_credit = item['credit']
    old_actual_order = record
    common_credit = 0
    tie_counts = []
    for row in [item['initial']] + item['rows']:
        sat = c.odd_saturation(row['basis'])
        if not sat[0][0] == 1:
            raise AssertionError('exact mathematical obligation failed')
        nu = c.v2(sat[1][1])
        n = sum((abs(x) for x in row['vector'])) // c.odd_part(math.gcd(*row['vector']))
        if not n < 1 << nu:
            raise AssertionError('exact mathematical obligation failed')
        tie_counts.append(count(-sat[0][1], nu, n))
    for row in item['rows']:
        actual_order = inspect(row['basis'], alpha, precision)
        new_record = max(record, actual_order)
        norm, v = rootfree_min(alpha, new_record)
        odd = c.odd_part(row['basis'][0][0] * row['basis'][1][1])
        newpair = [odd * x for x in v]
        if not c.in_lattice(newpair, row['basis']):
            raise AssertionError('exact mathematical obligation failed')
        if not (newpair[0] * alpha + newpair[1]) % (1 << new_record) == 0:
            raise AssertionError('exact mathematical obligation failed')
        scale = 3 if row['kind'] == 'degree' else 1
        carried_pair = [scale * x for x in pair]
        k_image = b.minimal_multiplier(carried_pair, row['basis'])
        residue = (carried_pair[0] * alpha + carried_pair[1]) % (1 << precision)
        if not residue:
            raise AssertionError('increase the finite-prefix precision for this test')
        k_order = 1 << max(0, new_record - c.v2(residue))
        multiplier = math.lcm(k_image, k_order)
        moved = [multiplier * x for x in carried_pair]
        if not c.in_lattice(moved, row['basis']):
            raise AssertionError('exact mathematical obligation failed')
        if not (moved[0] * alpha + moved[1]) % (1 << new_record) == 0:
            raise AssertionError('exact mathematical obligation failed')
        credit = new_record - record - c.v2(multiplier)
        newq = Fraction(1 << new_record, norm)
        transported = oldq * Fraction(2) ** credit
        if not (credit >= 0 and newq >= transported):
            raise AssertionError('exact mathematical obligation failed')
        output.append(
            {
                'L': row['L'],
                'M': row['M'],
                'kind': row['kind'],
                'coefficient_order': row['T'],
                'image_order': actual_order,
                'retained_order': new_record,
                'multiplier': multiplier,
                'credit': credit,
                'renewal_ratio': str(newq / transported),
                'norm': norm,
                'vector': newpair,
                'q': str(newq),
            }
        )
        pair, record, oldq = (newpair, new_record, newq)
        common_credit += (
            row['credit'] + actual_order - old_actual_order - (row['T'] - old['T'])
        )
        old_actual_order, old = (actual_order, row)
    result = {
        'block': item['block'],
        'codes': item['codes'],
        'operations': len(output),
        'initial_order': initial_order,
        'final_order': record,
        'original_credit': raw_credit,
        'common_order_credit': common_credit,
        'retained_order_credit': sum((r['credit'] for r in output)),
        'gain_bits': math.log2(oldq / initial),
        'gain_ratio': str(oldq / initial),
        'ties': sorted(set(tie_counts)),
        'rows': output,
    }
    return result


def controls(levels):
    result = []
    for p, e, x0 in [
        (3, 1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, -1, 1),
        (3, 1, 6),
    ]:
        x, bits = (x0, [])
        precision = max(levels) + 20
        for _ in range(precision + 10):
            bits.append(x & 1)
            x = (p * x + e) // 2 if x & 1 else x // 2
        mod = 1 << precision
        q = 2 * pow(p, -1, mod) % mod
        f, _ = c.series_from_parities(bits)
        alpha = -e * sum((v * pow(q, n, mod) for n, v in f.items())) % mod
        N = (p - 2) * x0 + e
        if not alpha == N:
            raise AssertionError('exact mathematical obligation failed')
        previous = None
        paid = 0
        initial = final = None
        for level in levels:
            norm, vector = rootfree_min(alpha, level)
            potential = Fraction(1 << level, norm)
            if not potential <= N:
                raise AssertionError('exact mathematical obligation failed')
            if initial is None:
                initial = potential
            final = potential
            if previous is not None:
                oldlevel, oldvector, oldq = previous
                value = oldvector[0] * N + oldvector[1]
                if not value != 0:
                    raise AssertionError('exact mathematical obligation failed')
                cost = max(0, level - c.v2(value))
                credit = level - oldlevel - cost
                if not (credit >= 0 and potential >= oldq * Fraction(2) ** credit):
                    raise AssertionError('exact mathematical obligation failed')
                paid += credit
            previous = (level, vector, potential)
        if not paid == 0:
            raise AssertionError('exact mathematical obligation failed')
        result.append(
            {
                'p': p,
                'e': e,
                'x0': x0,
                'N': N,
                'credit': paid,
                'initial': str(initial),
                'final': str(final),
            }
        )
    return result
