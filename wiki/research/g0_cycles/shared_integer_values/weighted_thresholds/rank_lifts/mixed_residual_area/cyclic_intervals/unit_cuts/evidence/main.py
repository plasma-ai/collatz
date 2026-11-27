"""Exact evidence for unit-sensitive profile cuts and their limitations.

From the repository root:
uv run --no-sync python -B wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/main.py

Reconstructs all witnesses, all twelve dyadic graphs d=1,...,2048, all
surviving thresholds and fourteen rational duals. Also checks the compact
70-vertex counterexample, sharp logarithms, literal controls, residue-prefix
capacity, noncentral descent, terminal and shear failures. Standard library
and tools.Checker only; no optimizer, network or cached success input.
All verdict arithmetic is exact and checks survive python -O. Normally a
few minutes, below 4 GiB. This author replay awards no independent tier.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import accumulate, product
from pathlib import Path

from util import arithmetic, capacity, finite, noncentral, weights
from util.checks import need

from tools import Checker, evidence_parser


def local_checks():
    word = json.loads(
        (Path(__file__).parent / 'assets/rational_word.json').read_text()
    )['word']
    z, q = arithmetic.cycle(word)
    a = arithmetic.gaps(z, q)
    need(
        (len(word), sum(word), q) == (41, 65, 420491770248316829),
        'rational source denominator',
    )
    need(
        min(z) == 117008044050673041251 and min(a) == 3661732924826045045,
        'rational source height and gap',
    )
    need(arithmetic.floors(a, q, 12), 'all modulus-24 rank floors')
    need(
        arithmetic.branch(a, q, 1) == arithmetic.branch(a, q, 2) == 'strict',
        'nonempty propagation domain',
    )
    a = [50, 25, 24, 25, 24, 25, 24, 25, 24, 25, 48]
    x = [3 + 2 * j + 2 * s for j, s in enumerate(accumulate(a))]
    need(
        arithmetic.cut_ok(a) and 16 * max(x) >= 27 * min(x) + 23,
        'terminal witness cut and height',
    )
    need(
        all(v % 2 and v % 3 for v in x) and (3 * x[0] + 1) // 2 == x[1],
        'terminal witness residues and minimum row',
    )
    need(
        6 * max(a) <= sum(a) and 233 not in x and (3 * 155 + 1) // 2 == 233,
        'terminal missing literal row',
    )
    ds = [1, 2, 4, 8, 16, 32, 64, 128]
    need(
        [arithmetic.branch(a, 1, d) for d in ds]
        == [
            'strict',
            'strict',
            'central',
            'strict',
            'strict',
            'strict',
            'strict',
            'zero',
        ],
        'first loss differs from last transition',
    )
    need(
        arithmetic.zero_checks()['exact_proposition_checks'] == 2766,
        'terminal characterization coverage',
    )
    count = 0
    for K in (2, 3):
        for a in product(range(9), repeat=K):
            for d in (1, 2, 4):
                need(
                    arithmetic.shear_strict(a, d) == any(v % (6 * d) for v in a),
                    'finite shear classification',
                )
                count += 1
    need(
        count == 2430 and len(arithmetic.controls()) == 9,
        'shear coverage and literal controls',
    )


def noncentral_checks():
    need(noncentral.pattern_classes(3, 3) == 39, 'small exact pattern classes')
    bound = (F(64) - F(72, 22)) / (F(3, 22) - F(3, 4) ** 6 / 2)
    need(int(bound) == 1281, 'packing width')
    need((16 * 1281 - 23) // 11 == 1861 and 1861 + 1281 == 3142, 'height bound')
    descent = noncentral.no_cycle_below(3142)
    need(
        descent['ok'] and descent['max_steps'] == 51, 'complete finite minimum descent'
    )


def capacity_checks():
    tests = [
        capacity.prefix_test(128, 5, 8),
        capacity.prefix_test(256, 5, 8),
        capacity.prefix_test(16, 2, 4),
    ]
    need(sum(row['words'] for row in tests) == 118, 'prefix coverage')
    need(capacity.rational_envelope(48) < F(1, 50), 'uniform outer envelope')
    r = F(65536, 84375)
    need(F(41, 33) * r < 1, 'first envelope term decreases from j=4')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        for name, test in [
            ('terminal, shear and rational-domain witnesses', local_checks),
            ('pattern packing and noncentral finite closure', noncentral_checks),
            ('prefix capacity and rational envelope', capacity_checks),
        ]:
            test()
            checker.check(name, True)
        need(finite.graph_compare() == 4834, 'least-label direct comparisons')
        report = finite.full_duals()
        need(
            report['certificates'] == 14 and report['thresholds'] == 126,
            'complete finite certificate coverage',
        )
        checker.check(
            'twelve complete graphs and fourteen exact dual certificates', True
        )
        report = weights.counterprofile()
        need(
            report['K'] == 70 and not report['expanded_giant_integers'],
            'compact counterprofile',
        )
        need(
            weights.positive_carry_cycles() == (9, 18), 'sharp positive-carry controls'
        )
        need(
            len(weights.controls()['native_controls']) == 9,
            'literal multiplier, sign and offset controls',
        )
        checker.check('coarse counterexample, summable unit weights and controls', True)
    except (
        ValueError,
        TypeError,
        KeyError,
        IndexError,
        OSError,
        ZeroDivisionError,
        StopIteration,
    ) as exc:
        checker.check('exact evidence obligation', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
