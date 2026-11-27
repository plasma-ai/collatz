"""Exact finite source, boundary, fiber, endpoint-rank and metric evidence.

The default reconstructs all finite domains listed in evidence/_index.md.
--quick explicitly restricts their ranges. The infinite statements require
proofs; these computations do not establish cofinal height estimates.
No cached success or private input is used. Actual retained polynomial rows
are witnesses, reconstructed and checked against the literal source.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import boundary
from checks import CHECKER, require
import arithmetic_scope
import continued_rank
import coupled
import coupled_jets
import digital_grid
import even_source
import exact_jets
import full_fiber
import metric
import paid_witnesses
import phase_price
import profiles
import relaxed_phase
import structural
import tape_pencils
import third_fiber


def run(quick):
    out = {}
    out['arithmetic_scope'] = arithmetic_scope.run()
    out['paid_pairs'] = paid_witnesses.run(quick)
    out['jet_identity'] = exact_jets.identity_checks()
    out['operators'] = [structural.operator_check(k) for k in range(1, 9)]
    plateau = structural.plateau_check()
    require(
        (plateau['source_rank'], plateau['reduced_degree'], plateau['reduced_order'])
        == (12, 21, 56),
        'exact plateau all-cut counterexample',
    )
    out['plateau'] = plateau
    for d in (1, 3, 5, 9, 17, 101):
        require(
            Fraction(d + abs(d - 2 * (d // 2)), d) == 1 + Fraction(1, d),
            'odd infimum need not be attained',
        )
    print(
        'Actual paid witnesses, boundary identity, operator products and plateau checked.',
        flush=True,
    )

    phase_cases = [
        (h, m, J)
        for h in ((2, 4) if quick else (2, 3, 4, 5))
        for m in ((2, 3) if quick else (2, 3, 5, 8))
        for J in sorted({0, 1, min(4, (h - 1) * m - 1), (h - 1) * m - 1})
    ]
    out['phase_sources'] = [relaxed_phase.case(*args) for args in phase_cases]
    out['phase_price'] = [
        phase_price.case(m)
        for m in ((3, 10) if quick else (3, 4, 6, 8, 10, 12, 18, 34))
    ]
    out['exact_phase_jets'] = [
        exact_jets.case(kind, 4 * m, K, m)
        for kind in ('original', 'phase')
        for m in ((3,) if quick else (3, 5, 8, 12))
        for K in ((0, 2) if quick else (0, 1, 2, 3, 4))
    ]
    out['boundary_filters'] = [
        boundary.run_case(kind, D, 2 * D - 1, jets, bits)
        for kind in ('ramp4', 'thue')
        for D in ((20,) if quick else (20, 32, 48))
        for jets in ((0, 2) if quick else (0, 1, 2, 3))
        for bits in ((0,) if jets == 0 else ((8,) if quick else (4, 8, 16, 24)))
    ]
    out['boundary_controls'] = [
        boundary.run_case(kind, 12, 23, jets, 12 if jets else 0)
        for kind in ('seed7', 'seed27', 'cycle1', 'minuscycle', 'five_cycle')
        for jets in (0, 1, 2)
    ]
    out['coupled'] = [
        coupled.case(D, mode)
        for D in ((32,) if quick else (32, 64, 96))
        for mode in ('raw', 'one', 'couple', 'both')
    ]
    out['coupled_jets'] = [
        coupled_jets.case(D, K)
        for D in ((32,) if quick else (32, 64, 96))
        for K in ((1, 2) if quick else (1, 2, 3, 5, 9, 13))
    ]
    out['even'] = [
        even_source.case(D, K)
        for D in ((32,) if quick else (16, 32, 48, 64, 96, 128))
        for K in (0, 1)
    ]
    print(
        'Full boundary filters, relaxed phase sources, prefix prices and both controls checked.',
        flush=True,
    )

    out['fibers'] = [
        full_fiber.compute('thue', D, 2 * D - J)
        for D in ((16, 32) if quick else (16, 24, 32, 48, 64))
        for J in ((0, 8) if quick else (0, 2, 4, 8))
    ]
    out['fiber_controls'] = [
        full_fiber.compute(kind, D, 2 * D - J)
        for kind, D, J in [
            ('seed27', D, J) for D in (2, 8, 12, 16) for J in (0, 2) if 2 * D - J > D
        ]
        + [('seed7', 8, 2), ('cycle1', 8, 2)]
    ]
    out['phase_fibers'] = []
    for m in (3, 6) if quick else (3, 4, 6, 8, 12, 16):
        for J in (0, 2):
            D, L = 4 * m, 8 * m - J
            c, pre = boundary.source('ramp', 4 * (m - 2), 10 * L + 200)
            rec = full_fiber.compute('original_h4', D, L, (c, pre, 1))
            rec.update(m=m, J=J)
            out['phase_fibers'].append(rec)
    out['profiles'] = []
    for kind in ('slow_thue', 'plateau', 'shallow', 'bounded_gaps'):
        for D in (32,) if quick else (32, 64):
            for anchor in (0, 8, 9) if kind == 'shallow' else (0, 8):
                L = 2 * D - 8
                data = profiles.literal(kind, anchor, 10 * L + 200)
                rec = full_fiber.compute(kind, D, L, data)
                rec.update(anchor=anchor)
                out['profiles'].append(rec)
    print(
        'Full image kernels, paid odd lifts, original prefixes and shallow bursts checked.',
        flush=True,
    )

    out['third'] = [
        third_fiber.case(kind, D)
        for kind in ('thue', 'seed7', 'cycle1', 'minuscycle', 'five_cycle')
        for D in (
            ((8, 16, 24) if quick else (8, 12, 16, 24, 32, 48, 64))
            if kind == 'thue'
            else (8, 12)
        )
    ]
    out['metric'] = [
        metric.case('thue', D, J)
        for D in ((16, 32) if quick else (16, 32, 64, 128))
        for J in (0, 8)
    ]
    out['metric'] += [
        metric.case('original_h4', 4 * m, 0, m)
        for m in ((3, 6) if quick else (3, 4, 6, 8, 12, 16))
    ]
    out['metric'] += [metric.case('seed27', D, 2) for D in (8, 12, 16)]
    out['metric'] += [metric.case(kind, 8) for kind in ('seed7', 'cycle1')]
    out['continued'] = [
        continued_rank.case(kind, 100, 24 if quick else 40)
        for kind in ('thue', 'ramp4', 'seed7', 'cycle1')
    ]
    print(
        'Third-channel controls, exact Gauss metrics and endpoint determinants checked.',
        flush=True,
    )

    cases = [('ramp:1:1', 12, 1, 1, 0)]
    if not quick:
        cases += [
            ('ramp:3:1', 26, 1, 1, 0),
            ('thue:1:1', 26, 1, 1, 0),
            ('thue:3:1', 26, 1, 1, 0),
            ('plateau:1', 26, 1, 1, 0),
            ('thue:1:1', 16, 2, 2, 0),
            ('thue:1:1', 18, 1, 4, 0),
            ('ramp:1:1', 16, 2, 2, 0),
        ]
    out['hankel'] = [tape_pencils.case(*args) for args in cases]
    require(
        (out['hankel'][0]['Vdet'], out['hankel'][0]['V'], out['hankel'][0]['H'])
        == (1224, 2446, 1252),
        'certified complete-tail Hankel calibration',
    )
    require(
        out['hankel'][0]['short_V'] == 2440,
        'insufficient-prefix valuation counterexample',
    )
    out['digital'] = [
        digital_grid.case(spec, n)
        for spec in ('thue:1:1', 'ramp:1:1')
        for n in ((2,) if quick else (2, 3, 4))
    ]
    print('Certified seed tails and binary rectangles checked.', flush=True)
    return out


def main():
    args = evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    if args.quick:
        print(
            'QUICK: reduced degrees, contact releases, phase and Hankel ranges.',
            flush=True,
        )
    data = run(args.quick)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / ('quick.json' if args.quick else 'full.json')).write_text(
        json.dumps(data, indent=2) + '\n'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
