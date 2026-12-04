"""Check finite record-depth constructions, not either open asymptotic gap."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from util import (
    annular_first,
    annular_second,
    carry_kernels,
    digit_shadow_checks,
    fast_shadow,
    fixed_blocks,
    forward_blocks,
    gap_local_graphs,
    gap_residues,
    gap_returns,
    guarded_cf,
    guarded_gap,
    guarded_order,
    induced_returns,
    odd_windows,
    ordered_cocycles,
    ordered_returns,
    phase_coboundary,
    phase_defects,
    phase_policy,
    phase_repetition,
    quotient_carries,
    real_cocycle,
    record_chains,
    record_resets,
    restricted_poles,
    return_certificates,
    return_halving,
    return_probes,
    return_shortening,
    shadow_repairs,
    spatial_certificates,
    spatial_gaps,
    transport_checks,
    tuple_transport,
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


def run(checker: Checker, name: str, function: Callable[[], None]) -> None:
    """Report one mathematical evidence leg through the shared checker."""
    try:
        function()
    except Exception as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def main() -> int:
    """Run the declared finite evidence and return its checked exit status."""
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--shadow-repairs-only',
        action='store_true',
        help='Run only exact digit graphs, occupation, fixed-shadow and defect repairs.',
    )
    parser.add_argument(
        '--correction-memory-only',
        action='store_true',
        help='Run only source descent, phase memory, defects and FAST shadow checks.',
    )
    arguments = parser.parse_args()
    root = Path(__file__).resolve().parent
    expected = json.loads((root / 'assets' / 'expected.json').read_text())
    witnesses = json.loads((root / 'assets' / 'witnesses.json').read_text())
    checker = Checker()
    run(
        checker,
        'digit graphs, occupation and all-time shadow controls',
        digit_shadow_checks.run,
    )
    run(
        checker, 'fixed-shadow transfer and ordered forward defects', shadow_repairs.run
    )
    if arguments.shadow_repairs_only:
        return checker.finish()
    run(checker, 'return shortening', return_shortening.run)
    run(checker, 'return halving', return_halving.run)
    run(checker, 'quotient carries', quotient_carries.run)
    run(checker, 'fast shadow', fast_shadow.run)
    run(checker, 'real cocycle', real_cocycle.run)
    run(checker, 'phase policy', phase_policy.run)
    run(checker, 'phase repetition', phase_repetition.run)
    run(checker, 'phase coboundary', phase_coboundary.run)
    run(checker, 'phase defects', phase_defects.run)
    if arguments.correction_memory_only:
        return checker.finish()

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
            'fixed-count lifetime, real interval cover and distinctness control',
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
            'full phase maps, CRT, correction polynomials and restricted windows',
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
    for name, function in (
        (
            'complete critical-return and primitive-square finite certificates',
            return_certificates.run,
        ),
        (
            'real shadows, correction walks, annuli and rational return controls',
            return_probes.run,
        ),
        (
            'complete sub-record trees and ordered ascent-chain controls',
            record_chains.run,
        ),
        ('first native annular return and complete residue masks', annular_first.run),
        (
            'second native annular return, moving cuts and relaxed-cycle witness',
            annular_second.run,
        ),
        ('adjacent-gap relaxation and spatial carry compatibility', spatial_gaps.run),
        (
            'anchored native cylinders and all-parameter finite cut certificate',
            spatial_certificates.cuts,
        ),
        (
            'common-residue tuples, complete phase cells and spatial masks',
            spatial_certificates.relative,
        ),
        (
            'characteristic phase recursion and exact native relative composition',
            spatial_certificates.blocks,
        ),
        (
            'coherent pair lifts, relative poles and failed spatial shortcuts',
            spatial_certificates.witnesses,
        ),
        (
            'finite good-time shadows and symbolic record-rate separation',
            spatial_certificates.shadows,
        ),
        (
            'complete cyclic carry kernels and all-period boundary certificates',
            carry_kernels.run,
        ),
        (
            'exact original-base triple counts and finite lower families',
            tuple_transport.counts,
        ),
        (
            'open carry compression with complete endpoint masses',
            tuple_transport.open_maps,
        ),
        (
            'common-cut triple refunds and native sign/multiplier controls',
            tuple_transport.controls,
        ),
    ):
        run(checker, name, function)
    for name, function in (
        (
            'native span dictionary, reverse transport and repeated corrections',
            transport_checks.run,
        ),
        (
            'deterministic A returns, complete shared-base masks and finite sources',
            induced_returns.run,
        ),
        (
            'exact first returns, finite ordered rank loss and arithmetic controls',
            ordered_returns.run,
        ),
    ):
        run(checker, name, function)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
