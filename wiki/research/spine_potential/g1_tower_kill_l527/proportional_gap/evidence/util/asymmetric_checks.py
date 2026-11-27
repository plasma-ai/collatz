"""Replay asymmetric sources, exact ideal failures, quotient metrics and Bezout repairs."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from util import (
    asymmetric_bezout,
    asymmetric_formula_checks,
    asymmetric_kernel,
    asymmetric_minors,
    asymmetric_quotient,
    asymmetric_transfer,
    asymmetric_windows as aw,
)


def check_pair(checker):
    """Check the retained integer inputs directly, without lattice reduction."""
    path = Path(__file__).resolve().parents[1] / 'assets/asymmetric_h24_pair.json'
    data = json.loads(path.read_text())
    h, m, a, eta = (data[key] for key in ('h', 'm', 'a', 'eta'))
    ds = data['ds']
    aw.require(
        (h, m, a, eta, ds) == (24, 86, 3, 1, list(range(-4, 6))),
        'retained finite pair uses the stated input sequence',
    )
    forms = []
    outputs = []
    raw_k = m + h + 1
    raw_value = (
        26 * (raw_k * (raw_k - 1) // 2 - 2 * h * raw_k) + 275 * (raw_k - 2 * h) - 200
    )
    for d in ds:
        A, C, _, _ = aw.forms(h, m, d, a, eta)
        pair, scale = aw.primitive([A, C])
        forms.append(
            (*pair, raw_value + 20 * (aw.vp_int(scale.p, 2) - aw.vp_int(scale.q, 2)))
        )
    precision = 12000
    bank = aw.bank(a, eta, 10, precision)
    for witness in data['pair_witness']:
        y = [int(x) for x in witness['input']]
        aw.require(len(y) == 20 * len(ds), 'all integer input coordinates are present')
        multipliers = [
            sum((y[20 * i + j] * aw.monomial(j) for j in range(20)), aw.ZERO)
            for i in range(len(ds))
        ]
        A = sum((aw.mul(z, row[0]) for z, row in zip(multipliers, forms)), aw.ZERO)
        C = sum((aw.mul(z, row[1]) for z, row in zip(multipliers, forms)), aw.ZERO)
        for e, weight in zip((3, 8, 11, 15, 16), (1, 2, 2, 2, 2)):
            aw.require(
                aw.project(aw.mul(A, aw.monomial(e))) == weight * aw.project(A),
                'five descent equations on the explicit input',
            )
        c1, c0 = int(aw.project(A)), int(aw.project(C))
        gcd = math.gcd(c1, c0)
        aw.require(gcd > 0, 'the explicit output is nonzero')
        primitive = (c1 // gcd, c0 // gcd)
        aw.require(
            primitive == (int(witness['c1']), int(witness['c0'])),
            'complete output gcd and primitive pair',
        )
        residue = (primitive[0] * bank - primitive[1]) % (1 << precision)
        aw.require(residue != 0, 'bank precision resolves a nonzero residual')
        value = aw.vp_int(residue, 2)
        lower = min(
            row[2] + aw.v20(z) for z, row in zip(multipliers, forms) if z
        ) // 20 - aw.vp_int(gcd, 2)
        triangle = 0
        for i, (AA, CC, _) in enumerate(forms):
            for j in range(20):
                monomial = aw.monomial(j)
                triangle += abs(y[20 * i + j]) * (
                    abs(int(aw.project(aw.mul(monomial, AA))))
                    + abs(int(aw.project(aw.mul(monomial, CC))))
                )
        triangle_bits = (triangle // gcd).bit_length()
        one_bits = (abs(primitive[0]) + abs(primitive[1])).bit_length()
        aw.require(
            (value, lower, triangle_bits, one_bits)
            == tuple(
                witness[key]
                for key in ('value', 'lower_value', 'triangle_bits', 'one_norm_bits')
            ),
            'fresh exact bank value and complete ordinary norms match the witness',
        )
        aw.require(
            lower - triangle_bits >= 26 and value >= lower and value < precision - 100,
            'fully paid finite positive margin',
        )
        outputs.append(primitive)
    checker.check(
        'two explicit original-bank outputs with paid margins at least26',
        len(outputs) == 2
        and outputs[0][0] * outputs[1][1] != outputs[0][1] * outputs[1][0],
    )


def run(checker, quick=False):
    sys.set_int_max_str_digits(1000000)
    print(
        'Reconstructing power-subfield restrictions and asymmetric field formulas.',
        flush=True,
    )
    for d, dimension, phases in (
        (1, 15, 2),
        (2, 6, 4),
        (4, 1, 4),
        (5, 2, 10),
        (10, 2, 20),
        (20, 1, 20),
    ):
        matrix = aw.fmpz_mat(
            [
                [
                    int(
                        aw.project(aw.mul(aw.monomial(j), aw.monomial(e)))
                        - weight * aw.project(aw.monomial(j))
                    )
                    for e, weight in zip((3, 8, 11, 15, 16), (1, 2, 2, 2, 2))
                ]
                for j in range(0, 20, d)
            ]
        )
        period = next(
            p
            for p in range(1, 21)
            if (26 * p * p) % d == 0
            and all(
                (26 * p * ell + 13 * p * p + b * p) % d == 0
                for ell in range(p)
                for b in (282, 262)
            )
        )
        checker.check(
            f'Q(t^{d}): actual descent intersection and direct phase split',
            20 // d - matrix.rank() == dimension and 2 * period == phases,
        )
    aw.require(
        3**17 < 2**27 and 3**12 > 2**19,
        'exact logarithm bounds in the two rate comparisons',
    )
    count = 0
    for h in (3, 4, 6, 8):
        for d in sorted(set((-h + 1, -2, -1, 0, 1, 2, h - 1))):
            if abs(d) >= h:
                continue
            for a, eta in ((3, 1), (3, -1), (5, 1)):
                asymmetric_formula_checks.one(h, 3 * h, d, a, eta)
                count += 1
    checker.check(
        '78 exact asymmetric orders, complete scales and coordinate norms', count == 78
    )
    for h, D in ((5, 1), (6, 2), (8, 3), (12, 3), (16, 4)):
        for a in (3, 5):
            aw.check_normal(h, 3 * h, D, a)
    checker.check(
        'ten exact degree-two normal-form families and original-source relations', True
    )
    for h in (6, 12, 24, 40):
        for d in sorted(set((-2, h // 6 - 2))):
            for a in (3, 5):
                aw.local_relation(h, (18 * h + 2) // 5, d, a)
    checker.check(
        'sixteen reversible local source relations with full denominators', True
    )
    print('Reconstructing the exact transfer and quotient covolumes.', flush=True)
    covolumes = {
        6: 2877.65628,
        12: 7529.74561,
        18: 13924.68102,
        24: 22644.87088,
        30: 33470.53057,
        36: 45843.16597,
        48: 77086.80166,
    }
    for h in (6, 12) if quick else (6, 12, 18, 24, 30, 36, 48):
        rec = asymmetric_transfer.transfer(
            h, 18 * h // 5, h // 6, check=True, quotient=True
        )
        aw.require(rec['uniform_input_budget'] > 0, 'finite positive safe input budget')
        checker.check(
            f'h={h}: descriptive quotient log from fresh exact determinants',
            rec['quotient_logcovol'] == covolumes[h],
        )
        if h == 48:
            checker.check(
                'full safe transfer denominator at h48',
                (rec['safe']['den_bits'], rec['safe']['num_bits']) == (16707, 17047),
            )
    checker.check(
        'exact transfer identities, image indices and quotient covolume construction',
        True,
    )
    print('Comparing all maximal-minor ideals and the endpoint families.', flush=True)
    for h in (6, 12, 18, 24, 30, 36):
        rec = asymmetric_minors.run(h, 3)
        spread = 49 if h in (30, 36) else 1
        shifted = 49 if h == 36 else 1
        checker.check(
            f'h={h}: full minor ideal versus endpoint and shifted endpoint ideals',
            rec['spread_index']['other'] == str(spread)
            and rec['shifted_index']['other'] == str(shifted)
            and all(
                rec[key][v] == 0
                for key in ('spread_index', 'shifted_index')
                for v in ('v2', 'va')
            ),
        )
        if h == 6:
            checker.check(
                'adjacency misses exactly 2^54 times126735288001',
                (
                    rec['adjacent_index']['v2'],
                    rec['adjacent_index']['va'],
                    rec['adjacent_index']['other'],
                )
                == (54, 0, '126735288001'),
            )
    for h in (6, 12):
        rec = asymmetric_minors.run(h, 5)
        checker.check(
            f'a5,h={h}: endpoint ideal control', rec['spread_index']['other'] == '1'
        )
    checker.check(
        '172 uniform mixed-factor Bezout identities and fixed denominator7 inverses',
        asymmetric_bezout.replay() == 172,
    )
    print('Reconstructing integral local kernels and quotient metrics.', flush=True)
    for h in (6, 12) if quick else (6, 12, 18, 24, 36):
        rec = asymmetric_kernel.run(h)
        checker.check(
            f'h={h}: saturated local integer multiplier ideals',
            rec['independent_relations'] == 20 * (2 * (h // 6) - 1),
        )
    for h, a in ((6, 3), (6, 5)) if quick else ((6, 3), (12, 3), (36, 3), (6, 5)):
        rec = asymmetric_quotient.run(h, a, certificate=True)
        checker.check(
            f'h={h},a={a}: exact quotient metric and complete lift certificate',
            rec['quotient_rank'] == 55
            and rec['certified_margin']
            == rec['minimum_value'] - rec['complete_height_bound']
            == {(6, 3): -32, (12, 3): -29, (36, 3): -236, (6, 5): -418}[h, a],
        )
        print(json.dumps(rec), flush=True)
    if not quick:
        for h in (6, 8, 12, 20, 32, 48, 64):
            aw.covolume(h, (7 * h + 1) // 2)
        for h, bits in zip((8, 12, 16, 20, 24, 32, 40, 60), (1, 1, 1, 3, 3, 3, 11, 15)):
            D = max(2, 3 * h // 20)
            content = math.lcm(
                *(
                    int(aw.examine(h, (7 * h + 1) // 2, d)['extra_odd'])
                    for d in range(-D, D + 2)
                )
            )
            checker.check(
                f'h={h}: full individual-content lcm', content.bit_length() == bits
            )
            if h == 60:
                checker.check('individual contents are not all one', content == 30875)
    check_pair(checker)
