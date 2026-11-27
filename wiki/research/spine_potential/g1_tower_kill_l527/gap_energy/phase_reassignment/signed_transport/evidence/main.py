# evidence: full
"""Exact finite evidence for signed grouping and L3833--L3834.

All domains and limitations are stated in the adjacent evidence page.
The full run regenerates every fixture, search and dependent output.
It uses integer/rational arithmetic for all mathematical decisions.
"""

import contextlib
from fractions import Fraction
import json
from pathlib import Path
import sys
import traceback

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import grouping
import transfer


def retained_domains():
    """Check reported ranges and coverage against this run's exact results."""
    output = Path(__file__).resolve().parent / 'output'

    def read(name):
        return json.loads((output / f'{name}.json').read_text())

    def require(ok, message):
        if not ok:
            raise ValueError(message)

    require(
        read('grouping_audit')['signed_formula_checks'] == 423036, 'signed audit domain'
    )
    require(
        read('transfer_optimizer_audit')['optimizer_comparisons'] == 280720,
        'full-factor optimizer audit domain',
    )
    require(
        read('transfer_partial_audit')['comparisons'] == 120736,
        'partial-factor optimizer audit domain',
    )
    pairs = read('grouping_pair_rephase')
    require(sum(row['tested'] for row in pairs) == 7616, 'two-toll grid domain')
    folds = read('grouping_folding')
    require(
        len(folds) == 492 and sum(row['residual_sign'] > 0 for row in folds) == 405,
        'phase-folding grid and residual signs',
    )
    gcd_rows = read('grouping_gcd_fixtures')
    require(
        [
            (row['name'], row['partitions'], int(row['maximum_gcd_hex'], 16))
            for row in gcd_rows
        ]
        == [('crt', 3, 1), ('deep', 524287, 26827)],
        'complete positive partition census',
    )
    floors = {
        'deep:[0]': -9242,
        'deep:[0, 2, 3, 5, 6, 7, 9, 10, 12, 13, 16]': -9242,
        'deep:[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]': -4620,
        'deep:[0, 9]': -9240,
        'crt:[0]': -279,
        'deep suffix width=2': -8723,
        'deep suffix width=4': -7697,
        'deep terminal block': -9759,
        'crt terminal block': -363,
        'deep partial endpoint capture': -9257,
    }
    phase_counts = {
        'transfer_transfers': (79002, 327030),
        'transfer_packet_and_blocks': (62288, 269571),
        'transfer_partial_capture': (19572, 40481),
    }
    maxima = {}
    for filename, expected in phase_counts.items():
        records = read(filename)
        require(
            (
                sum(r['phases_tested'] for r in records),
                sum(r['candidate_checks'] for r in records),
            )
            == expected,
            f'{filename} exact declared domain',
        )
        for rec in records:
            value = Fraction(*(int(a, 16) for a in rec['norm_hex']))
            maxima[rec['label']] = max(maxima.get(rec['label'], Fraction(0)), value)
    require(set(maxima) == set(floors), 'every reported finite family is present')
    for label, value in maxima.items():
        lower = Fraction(2) ** floors[label]
        require(lower < value < 2 * lower, f'{label} exact integer Phi bracket')
    for name, floor in [('deep', -515), ('crt', -596)]:
        _, xs, z, _ = grouping.row_vector(name)
        old = grouping.ratio(xs + [-z])
        require(
            Fraction(2) ** floor < old < Fraction(2) ** (floor + 1),
            f'{name} full original Phi bracket',
        )
        if name == 'crt':
            gain = maxima['crt:[0]'] / old
            require(2**316 < gain < 2**317, 'fully paid CRT gain in the same norm')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    steps = [
        ('signed accounting and small integral counterexamples', grouping.audit),
        ('positive partitions and full grouping chain rule', grouping.two_scale),
        ('finite coefficient boxes and exact lattice-vector replay', grouping.lattice),
        ('paid single-toll splits', grouping.single_toll),
        ('two-toll pooled residuals', grouping.pair_rephase),
        ('whole-row phase folding', grouping.folding),
        ('sparse fixed-source cycle counterfamily', grouping.growing_counter),
        ('complete positive two-group gcd census', grouping.gcd_fixtures),
        ('signed grouping controls and seed-seven zero', grouping.controls),
        ('original-bank lifts and exact gcd transition', transfer.lift),
        (
            'coefficient optimizer and its primitive feasibility condition',
            transfer.optimizer_audit,
        ),
        ('full endpoint-factor capture', transfer.transfers),
        (
            'signed transfer identity and freshly generated winners',
            transfer.price_audit,
        ),
        (
            'signed suffix packets and terminal-block completion',
            transfer.packet_and_blocks,
        ),
        ('one partial endpoint-factor capture', transfer.partial_capture),
        (
            'partial-factor optimizer and freshly generated winners',
            transfer.partial_audit,
        ),
        ('negative-toll and multiplier-five transfer controls', transfer.controls),
        ('reported exact finite domains and Phi brackets', retained_domains),
    ]
    prerequisites = {
        transfer.price_audit: [transfer.transfers],
        transfer.partial_audit: [transfer.packet_and_blocks, transfer.partial_capture],
        retained_domains: [run for _, run in steps if run is not retained_domains],
    }
    completed = set()
    for label, run in steps:
        if not all(
            prerequisite in completed for prerequisite in prerequisites.get(run, [])
        ):
            checker.check(label, False, 'A required generator failed in this run.')
            continue
        try:
            with (output / f'{run.__module__}_{run.__name__}.txt').open('w') as stream:
                with contextlib.redirect_stdout(stream):
                    run()
        except Exception:
            checker.check(label, False, traceback.format_exc())
        else:
            completed.add(run)
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
