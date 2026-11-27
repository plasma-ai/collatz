# ruff: noqa: E402
"""Aggregate dyadic contacts with only the leading coefficient shared.

This is distinct from independent branch approximants (which multiply
denominators) and a common convolution (which identifies every coefficient).
The auxiliary branch values are eliminated exactly before every price.
"""

from __future__ import annotations

import math

from guards import require
from morphic import csk, fast_setup, price_exact

Q = csk.Q


def coupled(order, degree, multiple=2):
    degrees = [degree] * order if isinstance(degree, int) else list(degree)
    require(len(degrees) == order, 'len(degrees) == order')
    M = multiple * max(degrees)
    N = sum(degrees)
    count = order * (M + N + 4) + 20
    f, comps, s, bits = fast_setup(count)
    columns = [(rho, j) for rho in range(order) for j in range(degrees[rho] + 1)]
    rows = [
        [Q(int(rho == a) - int(rho == 0)) for rho, j in columns]
        for a in range(1, order)
    ]
    rows += [
        [f[order * (K - j) + rho] for rho, j in columns]
        for K in range(M + 1, M + N + 1)
    ]
    b = csk.kernel(rows)
    require(
        all((sum((x * y for x, y in zip(row, b))) == 0 for row in rows)),
        'all((sum((x * y for x, y in zip(row, b))) == 0 for row in rows))',
    )
    B = sum((b[i] for i, (rho, j) in enumerate(columns) if rho == 0))
    require(
        B
        and all(
            (
                sum((b[i] for i, (rho, j) in enumerate(columns) if rho == a)) == B
                for a in range(order)
            )
        ),
        'B and all((sum((b[i] for i, (rho, j) in enumerate(columns) if rho == a)) == B for a in range(order)))',
    )
    heads = [sum((f[order * l + rho] for l in range(M - j + 1))) for rho, j in columns]
    A = sum((x * y for x, y in zip(b, heads)))
    result = price_exact(B, A, s, bits, f'type1 m{order} d{degree} M{M}')
    result.update(
        order=order,
        degree=degree,
        M=M,
        contacts=N,
        first_contact=order * (M + 1),
        last_contact=order * (M + N) + order - 1,
    )
    bc = math.lcm(*(int(x.q) for x in b))
    bi = [int(x * bc) for x in b]
    bg = math.gcd(*bi)
    bi = [x // bg for x in bi]
    require(math.gcd(*bi) == 1, 'math.gcd(*bi) == 1')
    scale = Q(bc, bg)
    pair = [27 * B, 19 * B + 16 * (B + csk.C7 * A)]
    lift = [x * scale for x in pair]
    ic = math.lcm(*(int(x.q) for x in lift))
    image = [int(x * ic) for x in lift]
    ig = math.gcd(*image)
    pi = [x // ig for x in image]
    weights = [Q(62, order) + 16 * csk.C7 * head for head in heads]
    charge = Q(ic, ig) * sum((abs(x) * w for x, w in zip(bi, weights)))
    require(charge >= sum((abs(x) for x in pi)), 'charge >= sum((abs(x) for x in pi))')
    charge_bits = csk.mt.logq(charge)
    result.update(
        coefficient_gcd=math.gcd(*bi),
        coefficient_clear_bits=math.log2(bc),
        image_gcd_bits=math.log2(ig),
        charge_bits=charge_bits,
        charge_gain=result['prefix_H'] - charge_bits,
        normalized_charge_gain=(result['prefix_H'] - charge_bits) / result['prefix_H'],
        exact_charge_gain_negative=charge > 1 << result['prefix_H'],
    )
    return result
