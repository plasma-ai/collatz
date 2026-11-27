"""Re-test full-block transport with global integer-root-free optima."""

from __future__ import annotations

import math
from fractions import Fraction

from .envelope import rootfree_min
from .shared import common as c


def optimize(row):
    basis = row['basis']
    sat = c.odd_saturation(basis)
    common = math.gcd(*(x for vec in sat for x in vec))
    if not common & common - 1 == 0:
        raise AssertionError('exact mathematical obligation failed')
    primitive = [[x // common for x in v] for v in sat]
    if not (primitive[0][0] == 1 and primitive[1][0] == 0):
        raise AssertionError('exact mathematical obligation failed')
    modulus = primitive[1][1]
    nu = modulus.bit_length() - 1
    if not 1 << nu == modulus:
        raise AssertionError('exact mathematical obligation failed')
    residue = -primitive[0][1] % modulus
    norm, vector = rootfree_min(residue, nu)
    odd = c.odd_part(abs(basis[0][0] * basis[1][1]))
    lifted = [odd * common * v for v in vector]
    if not c.in_lattice(lifted, basis):
        raise AssertionError('exact mathematical obligation failed')
    value = Fraction(
        (1 << row['T']) * c.odd_part(math.gcd(*lifted)), sum(map(abs, lifted))
    )
    if not value == Fraction(1 << row['T'], common * norm):
        raise AssertionError('exact mathematical obligation failed')
    return (value, lifted)


def multiplier(v, basis):
    (a, b), (_, d) = basis
    x, y = v
    return a * d // math.gcd(a * d, x * d, a * y - b * x)


def run(walk):
    old = walk['initial']
    oldq, oldvec = optimize(old)
    rows = []
    for row in walk['steps']:
        newq, newvec = optimize(row)
        scaled = [(3 if row['kind'] == 'degree' else 1) * x for x in oldvec]
        k = multiplier(scaled, row['basis'])
        moved = [k * x for x in scaled]
        if not (c.in_lattice(moved, row['basis']) and c.integer_root_free(*moved)):
            raise AssertionError('exact mathematical obligation failed')
        credit = row['T'] - old['T'] - c.v2(k)
        transported = oldq * Fraction(2) ** credit
        if not transported == Fraction(
            (1 << row['T']) * c.odd_part(math.gcd(*moved)), sum(map(abs, moved))
        ):
            raise AssertionError('exact mathematical obligation failed')
        if not newq >= transported:
            raise AssertionError('exact mathematical obligation failed')
        rows.append(
            {
                'block': row['block'],
                'phase': row['phase'],
                'L': row['L'],
                'M': row['M'],
                'T': row['T'],
                'credit': credit,
                'renewal_bits': math.log2(newq / transported),
                'C_bits': math.log2(newq),
                'old_C_bits': math.log2(oldq),
                'vector': newvec,
                'multiplier': k,
            }
        )
        old, oldq, oldvec = (row, newq, newvec)
    summary = []
    for block in sorted({r['block'] for r in rows}):
        rs = [r for r in rows if r['block'] == block]
        entry = {
            'block': block,
            'operations': len(rs),
            'transport_credit': sum((r['credit'] for r in rs)),
            'renewal_bits': sum((r['renewal_bits'] for r in rs)),
            'total_gain_bits': rs[-1]['C_bits'] - rs[0]['old_C_bits'],
            'end_C_bits': rs[-1]['C_bits'],
        }
        summary.append(entry)
    return {'summary': summary, 'rows': rows}
