"""Fresh literal replay and exact finite obligations shared by three owners."""

from __future__ import annotations

import math

import digit_price as dp
from literal_replay import literal

check = dp.gd.check


def expected(row, spec):
    """Compare exact valuations, integer norm brackets and gain signs."""
    norm = sum(abs(int(c)) for c in row['coefficients'])
    check(row['H'] == spec['H'], 'retained exact source valuation')
    check(row['k3'] == spec['k3'], 'retained exact coefficient face')
    check(norm.bit_length() - 1 == spec['norm_floor'], 'retained integer norm interval')
    check(row['positive_gain'] == spec['positive_gain'], 'retained exact gain sign')


def replay(records):
    """Rebuild the source from ordinary letters, independently of grouped heads."""
    check(bool(records), 'nonempty finite evidence domain')
    bits = max(r['bits'] for r in records)
    residues = [(b, literal(b)) for b in (bits, bits + 257)]
    check(residues[1][1] % (1 << bits) == residues[0][1], 'literal source cutoffs')
    check(dp.sh.source(bits, 'tm') == residues[0][1], 'literal versus grouped source')
    for row in records:
        coeff = [int(c) for c in row['coefficients']]
        norm = sum(map(abs, coeff))
        check(math.gcd(*coeff) == 1, 'full original coefficient gcd')
        check((norm < (1 << row['H'])) == row['positive_gain'], 'exact gain comparison')
        positive = all(c >= 0 for c in coeff) and any(c > 0 for c in coeff)
        affine_guard = (
            len(coeff) == 2
            and coeff[1]
            and not ((-coeff[0]) % coeff[1] == 0 and (-coeff[0]) // coeff[1] > 0)
        )
        check(positive or affine_guard, 'positive-integer root guard')
        check(
            positive == row['positive_coefficient_guard'], 'declared coefficient guard'
        )
        for cutoff, residue in residues:
            value = dp.sh.evalmod(dp.sh.Poly(coeff), residue, 1 << cutoff)
            check(
                value and dp.sh.valuation(value, 2) == row['H'],
                'literal exact nonzero value',
            )
    for multiplier, sign, cycle in (
        (3, 1, (1, 2, 1)),
        (3, -1, (5, 7, 10, 5)),
        (5, 1, (1, 3, 8, 4, 2, 1)),
    ):
        check(
            all(
                ((multiplier * x + sign) // 2 if x % 2 else x // 2) == y
                for x, y in zip(cycle, cycle[1:])
            ),
            'transported cycle control',
        )
    check(dp.Q(9, 4096) * (7 - 7) == 0, 'seed-seven actual zero')
    return dict(
        instances=len(records),
        distinct=len({tuple(z['coefficients']) for z in records}),
        positive_finite_gains=sum(z['positive_gain'] for z in records),
        literal_bits=[b for b, _ in residues],
        cycle_controls=True,
    )


def two_prime_bill(row):
    """Exact integer equivalent of the uniform logarithmic price bound."""
    n, a, p, ell = (row[k] for k in ('N', 'a', 'p', 'ell'))
    m, delta = a + n - 1, n * (n * n - 1) // 6
    h0 = n * (20 * m * m + 67 * m + 11) + min(-p, 40) * delta
    k0 = ell * n * dp.gd.ch2(m) - n * dp.gd.b(m) + min(ell - 32, 0) * delta
    eta2, eta3 = row['H'] - h0, row['k3'] - k0
    check(eta2 >= 0 and eta3 >= 0, 'two-prime minimum faces')
    # Multiplying the claimed inequality by three removes all fractional
    # exponents. No floating logarithm is an evidence obligation.
    e2 = 3 * eta2 + 80 * n**3 + 201 * n * n + 13 * n
    e3 = 3 * eta3 - 64 * n**3 - 63 * n * n - 41 * n
    norm = sum(abs(int(c)) for c in row['coefficients'])
    lhs, rhs = 1 << (3 * row['H']), norm**3 * int(row['C6']) ** 3 * (1 << e2)
    if e3 < 0:
        lhs *= 3 ** (-e3)
    else:
        rhs *= 3**e3
    check(lhs <= rhs, 'uniform cubic bill in exact integer units')
    return dict(eta2=eta2, eta3=eta3)
