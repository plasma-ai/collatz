"""Check finite record-depth constructions, not either open asymptotic gap."""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    fixed_blocks,
    forward_blocks,
    gap_local_graphs,
    gap_residues,
    gap_returns,
    guarded_cf,
    guarded_gap,
    guarded_order,
    odd_windows,
    ordered_cocycles,
    record_resets,
    restricted_poles,
)
from util.blocks import census
from util.examples import (
    crossing_witnesses,
    literal_witnesses,
    pole_resets,
    return_witness,
    wide_swaps,
)
from util.languages import check_map
from util.native import require

from tools import Checker, evidence_parser


def run(checker, name, function):
    try:
        function()
    except Exception as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def main():
    arguments = evidence_parser(__doc__).parse_args()
    root = Path(__file__).resolve().parent
    expected = json.loads((root / 'assets' / 'expected.json').read_text())
    witnesses = json.loads((root / 'assets' / 'witnesses.json').read_text())
    checker = Checker()
    for a, c in ((3, 1), (3, -1), (5, 1)):
        run(
            checker,
            f'native language, DP and tree census: a={a}, c={c}',
            lambda a=a, c=c: check_map(a, c, expected['languages'][f'{a},{c}']),
        )
    run(
        checker,
        'literal, lane-charge and cycle witnesses',
        lambda: literal_witnesses(witnesses),
    )
    run(checker, 'zero-lift crossings and complete excursions', crossing_witnesses)
    run(checker, 'diverse return-word witness', return_witness)
    run(
        checker,
        'wide-strip native words and all finite swap choices',
        lambda: wide_swaps(witnesses),
    )
    for a, full, quick in ((3, 30, 12), (5, 12, 8)):
        limit = quick if arguments.quick else full
        run(
            checker,
            f'complete guarded blocks: a={a}, q<={limit}',
            lambda a=a, limit=limit: require(
                census(a, limit) == expected['blocks'][str(a)][: limit + 1],
                'declared complete block census',
                a,
                limit,
            ),
        )
    run(checker, 'native pole resets and subcritical penalty construction', pole_resets)
    for name, function in (
        (
            'odd-count window inequalities on every literal path through endpoint 256',
            odd_windows.run,
        ),
        (
            'fixed-count lifetime reduction, real interval cover and distinctness control',
            fixed_blocks.run,
        ),
        (
            'complete expanding five-step classes through seven blocks',
            forward_blocks.run,
        ),
        (
            'restricted periodic-pole reset cylinders and finite catalogue checks',
            restricted_poles.run,
        ),
        (
            'full phase maps, CRT concatenation, correction polynomials and restricted windows',
            guarded_cf.run,
        ),
        ('ordered map intersections and retained least endpoints', guarded_order.run),
        (
            'native pair differences, autocorrelations and all-phase gap first tests',
            guarded_gap.run,
        ),
    ):
        run(checker, name, function)
    for name, function in (
        (
            'signed gap residues, exact recurrence cells and finite survivor witnesses',
            gap_residues.run,
        ),
        (
            'ordered finite cocycles, exact confinement and wider-strip control',
            ordered_cocycles.run,
        ),
        (
            'complete critical returns through 64 and native phase-fibre controls',
            gap_returns.run,
        ),
        (
            'complete local-language graphs and no-AA rank certificates',
            gap_local_graphs.run,
        ),
        (
            'native first-record finite-pole resets in all three controls',
            record_resets.run,
        ),
    ):
        run(checker, name, function)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
