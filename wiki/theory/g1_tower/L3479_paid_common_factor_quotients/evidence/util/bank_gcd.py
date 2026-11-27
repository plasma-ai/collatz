"""Exact same-window bank gcd and a finite CRT witness to full index absorption."""

from __future__ import annotations

import json
import math

from flint import fmpq

from . import prefix_saturation as sat, projected_layers as proj


def run() -> int:
    """Reconstruct exact witnesses; decimal logarithms are descriptive only."""
    h, E, _Q, V, _ = sat.saturated(4, 0, 'zero', with_basis=True)
    H = V.hnf()
    a, b, d = (int(H[0, 0]), int(H[0, 1]), int(H[1, 1]))
    proj.lib.ck(
        int(H[1, 0]) == 0 and a > 0 and (d > 0),
        'exact certificate: int(H[1, 0]) == 0 and a > 0 and (d > 0)',
    )
    nu, ev = (int(proj.lib.v2(a)), int(proj.lib.v2(d)))
    proj.lib.ck(nu < E <= ev, 'exact certificate: nu < E <= ev')
    beta = fmpq(b, a)
    source_partial = sum(h, fmpq(0))
    proj.lib.ck(
        proj.lib.v2(source_partial - beta) >= E - nu,
        'exact certificate: proj.lib.v2(source_partial - beta) >= E - nu',
    )
    test = []
    for bank in [1, 2, 3, 5, 7, 11]:
        g = math.gcd(3 * bank * a + b, d)
        v = int(proj.lib.v2(g))
        source_v = int(proj.lib.v2(3 * bank + source_partial))
        proj.lib.ck(
            (v >= E) == (source_v >= E - nu),
            'exact certificate: (v >= E) == (source_v >= E - nu)',
        )
        if source_v < E - nu:
            proj.lib.ck(v == nu + source_v, 'exact certificate: v == nu + source_v')
        test.append(
            {
                'bank': bank,
                'v2_gcd': v,
                'source_agreement_bits': source_v,
                'odd_gcd_bits': (g >> v).bit_length(),
            }
        )
    kappa = 3
    power_three = 3 ** sat.three_clock(4, 'zero')(kappa)
    D = a * d
    proj.lib.ck(
        D % (2**E * power_three) == 0,
        'exact certificate: D % (2 ** E * power_three) == 0',
    )
    residual = D // (2**E * power_three)
    proj.lib.ck(
        all(math.gcd(3 * bank * a + b, d) % 3 for bank in [1, 2, 3, 5, 7, 11]),
        'exact certificate: all((math.gcd(3 * bank * a + b, d) % 3 for bank in [1, 2, 3, 5, 7, 11]))',
    )
    proj.lib.ck(
        a == power_three and math.gcd(3 * a, d) == 1,
        'exact certificate: a == power_three and math.gcd(3 * a, d) == 1',
    )
    finite_bank = -b * pow(3 * a, -1, d) % d
    if not finite_bank:
        finite_bank = d
    proj.lib.ck(finite_bank > 0, 'exact certificate: finite_bank > 0')
    proj.lib.ck(
        math.gcd(3 * finite_bank * a + b, d) == d,
        'exact certificate: math.gcd(3 * finite_bank * a + b, d) == d',
    )
    proj.lib.ck(
        proj.lib.v2(3 * finite_bank + source_partial) >= E,
        'exact certificate: proj.lib.v2(3 * finite_bank + source_partial) >= E',
    )
    proj.lib.ck((nu, ev, E) == (0, 6584, 6584), 'finite dyadic image indices')
    proj.lib.ck(residual.bit_length() == 148, 'finite residual index size')
    proj.lib.ck(finite_bank.bit_length() == 6729, 'finite CRT bank size')
    proj.lib.ck(math.gcd(residual, 6) == 1, 'residual index is prime to six')
    print(
        json.dumps(
            {
                'n': 4,
                't': 0,
                'E': E,
                'nu': nu,
                'vertical_v2': ev,
                'index_log': proj.log2(D),
                'residual_index_bits': residual.bit_length(),
                'residual_index_is_one': residual == 1,
                'q_projection_bits': a.bit_length(),
                'tests': test,
                'finite_bank_bits': finite_bank.bit_length(),
                'finite_bank_absorbs_entire_vertical_index': True,
                'asserts_actual_infinite_realizer': False,
            }
        )
    )
    return 0
