"""Exact auxiliary checks for the retained failure analysis."""

import math
from fractions import Fraction as F
from reset_common import qm, ex, ck

qmod = qm


def log(z):
    z = F(z)
    return math.log2(z.numerator) - math.log2(z.denominator)


def enc(z):
    if isinstance(z, F):
        return [z.numerator, z.denominator]
    raise TypeError(type(z))


def inspect(q, label, chosen):
    u, C, mu, row, sq = q.lift([1, 0])
    threshold = F(2 * q.b, q.bank_map[2])
    index = abs(ex.determinant(*q.image)) // 2**q.common_precision
    ck(
        abs(ex.determinant(*q.image)) == index * 2**q.common_precision,
        'first_tests: exact obligation 40',
    )
    rec = dict(
        label=label,
        D=q.D,
        L=q.L,
        eA_cost_upper=C / q.a,
        threshold=threshold,
        upper_below_threshold=C / q.a <= threshold,
        eA_square_lower=sq / q.a**2,
        ordinary_image_relative_index=index,
        direct_congruence_relative_index=1,
    )
    print(
        label,
        'eA upper bits',
        log(C / q.a),
        'threshold bits',
        log(threshold),
        'L2 lower bits',
        log(sq / q.a**2) / 2,
        flush=True,
    )
    print(
        'ordinary relative index',
        index,
        'direct congruence relative index',
        1,
        flush=True,
    )
    lower_bits, upper_bits = (53, 56) if label == 'burst' else (64, 65)
    ck(sq / q.a**2 > 2 ** (2 * lower_bits), 'first_tests: exact obligation 51')
    ck(C / q.a < 2**upper_bits, 'first_tests: exact obligation 52')
    ck(sq / q.a**2 > threshold**2, 'first_tests: exact obligation 53')
    allowed = [
        j
        for j in range(q.D + 1)
        if all(
            (not q.phi[n - j] for n in range(q.D + 1, q.L) if 0 <= n - j < len(q.phi))
        )
    ]
    rays = []
    for j in allowed:
        Q = [int(k == j) for k in range(q.D + 1)]
        P = [q.phi[k - j] if k >= j else 0 for k in range(q.D + 1)]
        ex.pair_check(P + Q, q.phi, q.D, q.L)
        A, B = q.evaluate(P + Q)
        ck(A >= 0 and B > 0, 'first_tests: exact obligation 65')
        rays.append([A, B])
    rec['nonnegative_contact_allowed_monomials'] = allowed
    rec['cone_image_rays'] = rays
    known_real = sum((F(c) * F(2, 3) ** i for i, c in enumerate(q.phi)))
    if label == 'burst':
        extended = ex.burst(3000)
        lower = sum((F(c) * F(2, 3) ** i for i, c in enumerate(extended)))
        last = max((i for i, c in enumerate(extended) if c))
        upper = lower + 8 * extended[last] * F(2, 3) ** last
    else:
        lower = upper = None
    rec['rows'] = []
    for v in chosen:
        A, B = v
        aa, bb, cc = q.bank_map
        const, linear = (aa * A + bb * B, cc * B)
        g = math.gcd(const, linear)
        p, h = (const // g, linear // g)
        root = -F(p, h) if h else None
        datum = dict(
            v=v,
            primitive=[p, h],
            root=root,
            integer_root_free=not (h and -p % h == 0 and (-p // h >= 1)),
            sign_guard=const * linear >= 0,
            nonunit_slope=abs(h) > 1,
            evaluated_opposite_sign=A * B < 0,
        )
        datum['in_known_reset_shadow_cone'] = B != 0 and 0 <= F(A, B) <= known_real
        if lower is not None:
            datum['above_infinite_burst_shadow_cone'] = F(A, B) > upper
            datum['below_infinite_burst_limit'] = F(A, B) < lower
        if rays:
            datum['in_nonnegative_Q_image_up_to_sign'] = B != 0 and min(
                (F(a, b) for a, b in rays)
            ) <= F(A, B) <= max((F(a, b) for a, b in rays))
        else:
            datum['in_nonnegative_Q_image_up_to_sign'] = False
        rec['rows'].append(datum)
        print(
            'row',
            v,
            'primitive',
            [p, h],
            'root sign',
            None if root is None else root > 0,
            'nonunit slope',
            abs(h) > 1,
            'Q-cone',
            datum['in_nonnegative_Q_image_up_to_sign'],
            flush=True,
        )
        print(
            'known shadow cone',
            datum['in_known_reset_shadow_cone'],
            'above infinite burst shadow cone',
            datum.get('above_infinite_burst_shadow_cone'),
            flush=True,
        )
    return rec
