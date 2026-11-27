"""Complete odd-cofactor orbit enumeration for one globally-pd comb bank."""

from fractions import Fraction
from math import gcd, log2

from sympy import n_order

from .checks import require
from .optimization import all_progressions, factor, power_class
from .relations import v2


def certify(row, finite):
    f, v, normal, G, items = all_progressions(row)
    minima = []
    for item in items:
        require(item['unbounded'], "comb_optimum: item['unbounded']")
        a = v2(item['E1'])
        B = abs(item['E1']) >> a
        C = item['E0'] // 2**a % B
        common = gcd(C, B)
        mod = B // common
        period = int(n_order(2, mod)) if mod > 1 else 1
        require(
            pow(2, period, mod) == 1 if mod > 1 else True,
            'comb_optimum: pow(2, period, mod) == 1 if mod > 1 else True',
        )
        for p, _ in factor(period):
            require(
                pow(2, period // p, mod) != 1,
                'comb_optimum: pow(2, period // p, mod) != 1',
            )
        inverse = pow(2, -1, B)
        residue = C
        minimum = None
        for e in range(period):
            odd = residue if residue % 2 else residue - B
            candidate = (abs(odd), odd, e)
            if minimum is None or candidate < minimum:
                minimum = candidate
            residue = residue * inverse % B
        require(residue == C, 'comb_optimum: residue == C')
        minima.append(
            dict(
                odd_content=item['g'],
                orbit_period=period,
                minimum_abs_odd=minimum[0],
                signed_odd=minimum[1],
                raw_precision_offset=a + minimum[2],
            )
        )
    U = min((i['minimum_abs_odd'] for i in minima))
    powers = []
    for item in items:
        a = v2(item['E1'])
        B = abs(item['E1']) >> a
        C = item['E0'] // 2**a % B
        for sign in (1, -1):
            answer = power_class(C, B, sign * U)
            if answer:
                e, period = answer
                powers.append(
                    dict(
                        odd_content=item['g'],
                        signed_odd=sign * U,
                        raw_precision_offset=a + e,
                        period=period,
                    )
                )
    require(powers, 'comb_optimum: powers')
    z = row['z0']
    h = gcd(*v)
    p, q = (v[0] // h, v[1] // h)
    nu = p * z + q
    direction = Fraction(abs(nu), U * (abs(p) + abs(q)))
    precision = finite['requested_raw_precision_cap']
    best = Fraction(*finite['best_ratio'])
    D = normal[2]
    require(
        p and q and (best < direction), 'comb_optimum: p and q and (best < direction)'
    )
    require(
        2 ** (precision + 1) * abs(p) > abs(D),
        'comb_optimum: 2 ** (precision + 1) * abs(p) > abs(D)',
    )
    require(
        2 ** (precision + 1) * abs(q) > abs(D) * z,
        'comb_optimum: 2 ** (precision + 1) * abs(q) > abs(D) * z',
    )
    require(
        2 ** (precision + 1) * 2 * (abs(p) + abs(q)) > abs(D) * (z + 1),
        'comb_optimum: 2 ** (precision + 1) * 2 * (abs(p) + abs(q)) > abs(D) * (z + 1)',
    )
    kappa = z * (1 if q > 0 else -1) - (1 if p > 0 else -1)
    require(
        all((item['signed_odd'] * D * kappa > 0 for item in powers)),
        "comb_optimum: all((item['signed_odd'] * D * kappa > 0 for item in powers))",
    )
    result = dict(
        z0=z,
        times=row['times'],
        all_content_tail_minima=minima,
        least_possible_odd_cofactor=U,
        minimal_cofactor_progressions=powers,
        limit_surplus=log2(direction),
        finite_best=finite['best'],
        exact_supremum_ratio=[direction.numerator, direction.denominator],
        global_certificate='Unattained supremum: finite representatives and every dyadic tail lie below this limit.',
    )
    return result
