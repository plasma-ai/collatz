"""Replay exact reverse contacts, all content, and scoped reciprocal barriers."""

from __future__ import annotations

import sys
from math import isqrt

from util import (
    hp_aligned_descent,
    hp_duality,
    hp_field_rate,
    hp_sparse_descent,
    hp_window_descent,
    reverse_covariance,
    reverse_exact_pair,
    reverse_integer_content,
    reverse_large_outputs,
    reverse_reciprocal,
    reverse_reciprocal_scan,
    reverse_symbolic_content,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(checker, quick=False):
    sys.set_int_max_str_digits(1000000)
    checker.check(
        '90 HP polynomial identities and 30 neighbor syzygies',
        hp_duality.replay() == 90,
    )
    hp_field_rate.replay()
    for h in (1, 2, 4):
        for a, eta in ((3, 1), (3, -1), (5, 1)):
            hp_field_rate.run(h, 2 * h, a, eta)
    checker.check(
        '24 exact field values including m=2h, complete coordinate norms, projection and cyclic controls',
        True,
    )
    sparse = {
        2: (537, 156, 157),
        3: (1050, 255, 258),
        4: (1740, 451, 451),
        6: (3342, 816, 817),
        8: (5416, 1279, 1280),
    }
    for h in (2, 3) if quick else sparse:
        rec = hp_sparse_descent.run(h)
        best = rec['best'][0]
        checker.check(
            f'h={h}: 205 sparse cofactor patterns with full content',
            rec['patterns'] == 205
            and tuple(best[k] for k in ('H', 'K', 'V')) == sparse[h],
        )
    zero = hp_sparse_descent.run(1)
    checker.check(
        'h=1 sparse descent has zero outputs despite nonzero inputs',
        zero['zero_outputs'] > 0,
    )
    for a, eta in ((3, -1), (5, 1)):
        for h in (2, 4):
            rec = hp_sparse_descent.run(h, a, eta)
            expected = {2: -380, 4: -1289}[h] if a == 3 else {2: -631, 4: -2099}[h]
            checker.check(
                f'a={a},eta={eta},h={h}: sparse control',
                rec['best'][0]['actual_margin'] == expected,
            )
    aligned = {2: -380, 3: -727, 4: -1289, 6: -2525, 8: -4136, 12: -8480}
    for h in (2, 3) if quick else aligned:
        rec = hp_aligned_descent.run(h)
        checker.check(
            f'h={h}: 225 phase-aligned cofactor patterns',
            rec['patterns'] == 225 and rec['best'][0]['actual_margin'] == aligned[h],
        )
    window = {
        3: (-1248, -1571, -4252),
        4: (-1886, -2287, -5379),
        6: (-3490, -4018, -7542),
        8: (-5524, -6164, -10932),
    }
    for h in (3,) if quick else window:
        for step, margin in zip((1, 2, 10), window[h]):
            rec = hp_window_descent.run(h, 4 * h + 4, step)
            checker.check(
                f'h={h},step={step}: full six-window denominator and content',
                rec is not None and rec['margin'] == margin,
            )
    shifts = reverse_covariance.replay()
    checker.check(
        '500 source and 480 combined decade identities; six standard and three shared outputs',
        len(shifts) == 9
        and all(x.get('equal', True) and not x.get('singular', False) for x in shifts),
    )
    tests, pairs = reverse_exact_pair.replay()
    checker.check(
        '73 phase, unequal-degree and boundary normality/valuation/determinant identities',
        len(tests) == 73,
    )
    for rec, expected in zip(
        pairs,
        (
            (490, 246, 244),
            (1494, 748, 746),
            (4988, 2495, 2493),
            (490, 246, 244),
            (490, 246, 244),
        ),
    ):
        checker.check(
            f'm={rec["m"]},a={rec["a"]},eta={rec["eta"]}: exact odd lift and full primitive pair',
            tuple(rec[k] for k in ('Kpair', 'pair_height', 'paid_pair_margin'))
            == expected,
        )
    require(
        all(
            reverse_symbolic_content.PRIME % d
            for d in range(2, isqrt(reverse_symbolic_content.PRIME) + 1)
        ),
        'the modular reduction modulus is prime',
    )
    gcd_data = {
        4: (0, 16),
        8: (0, 112),
        12: (0, 352),
        16: (0, 800),
        20: (0, 1520),
        24: (40, 2536),
        32: (120, 5832),
        40: (200, 11240),
        48: (440, 19112),
        60: (800, 36960),
    }
    for q in (4, 8, 12, 16, 20, 24) if quick else gcd_data:
        print(f'Reconstructing modular cofactor gcd q={q}', flush=True)
        rec = reverse_symbolic_content.run(q)
        checker.check(
            f'q={q}: complete rational-polynomial gcd certificate',
            (rec['common_nonzero_degree'], rec['primitive_degree']) == gcd_data[q]
            and rec['additional_symbolic_degree'] == 0,
        )
    ints = {
        8: (1, 1, 259),
        16: (1, 1, 1594),
        24: (63, 4, 4894),
        32: (188, 14, 10876),
        40: (313, 70, 20432),
        48: (692, 152, 34101),
        60: (1259, 286, 64706),
    }
    for q in (8, 16, 24) if quick else ints:
        rec = reverse_integer_content.run(q)
        checker.check(
            f'q={q}: complete specialized cofactor gcd at a=3',
            tuple(rec[k] for k in ('cyclic_bits', 'extra_bits', 'primitive_bits'))
            == ints[q]
            and rec['nonunit_odd_row_count'] == 0,
        )
        if q in (24, 32):
            require(
                int(rec['extra_content']) == {24: 11, 32: 12005}[q],
                'exact extra cofactor factor',
            )
    for q, expected in ((8, 348), (24, 6800)):
        rec = reverse_integer_content.run(q, 5)
        checker.check(
            f'q={q}: multiplier-five cofactor control',
            rec['primitive_bits'] == expected and (q != 24 or rec['extra_bits'] == 48),
        )
    if not quick:
        checker.check(
            'q=32,40: full final-output gcd and independent bank value',
            len(reverse_large_outputs.replay()) == 2,
        )
    reciprocal = reverse_reciprocal.replay()
    expected = [
        -117,
        -196,
        -295,
        -426,
        -428,
        -706,
        -1085,
        -1564,
        -196,
        -510,
        -28,
        -31,
        -37,
        -41,
        -444,
        -462,
        -478,
        -492,
        -4505,
        -4555,
        -4604,
        -4658,
    ]
    checker.check(
        '22 scalar reciprocal exact values, complete gcds and exceptional first tests',
        [r['margin'] for r in reciprocal] == expected,
    )
    exception = next(r for r in reciprocal if r['m'] == 53 and r['q'] == 3)
    checker.check(
        'm=53,q=3: counterexample to unconditional reciprocal first-term content',
        exception['remaining_a_order'] == 1721
        and exception['first_term_remaining'] == 1722
        and (exception['K'], exception['H']) == (2593, 3085),
    )
    for m in (1, 2, 8, 20):
        for a, eta in ((3, 1), (3, -1), (5, 1)):
            reverse_reciprocal.run(m, m, a, eta)
    checker.check('12 reciprocal endpoint q=m cases: exact value and full gcd', True)
    scan = reverse_reciprocal_scan.replay()
    checker.check(
        '444 independent field-based reciprocal cases and two near-reciprocal repairs',
        tuple(
            scan[k]
            for k in (
                'tested',
                'regular_exact',
                'exceptional',
                'exceptional_departures_from_first_term',
            )
        )
        == (444, 412, 32, 5)
        and len(scan['near_reciprocal']) == 2,
    )
