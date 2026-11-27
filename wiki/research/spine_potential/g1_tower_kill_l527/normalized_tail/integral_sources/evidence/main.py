"""Check literal coefficient sources and finite paid constructions.

Exact arithmetic: Python integers/Fraction and python-flint. The default checks
the finite domains stated on evidence/_index.md, including all degree updates
through 80, the seed-27 controls, the degree-80 odd index, and all finite-field
truncations of lengths 4, 6, 8. Quick mode reduces ranges as printed below.
Floating logarithms in output describe sizes only; certificate inequalities
are checked using integer powers. No asymptotic or shortestness conclusion.
Run from the repository: uv run --no-sync python <this file> [--quick].
Expected full runtime: several minutes, depending on exact matrix arithmetic.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from checks import CHECKER, require
import source
import source_controls
import factor_sequence
import character
import field_lemma
import degree_update
import contact_update
import saturation
import polynomial_basis
import cofactor_lift
import hermite_rows
import cumulative
import pencil_normal
import decimated_determinant
import moment_pair
import pole_products
import functional_transport
import two_point_pade
import two_point_image
import cyclotomic_jets
import image_compare
import defect_image
import grid_checks
import logical_controls


def paid_at_least(record, bits):
    require(not record['zero_image'], 'nonzero evaluated coefficient pair')
    cost = int(record['raw_cost'])
    content = int(record['gcd'])
    require(
        Fraction(2) ** record['V'] * content > cost * 2**bits,
        f'exact paid saving exceeds {bits} bits',
    )


def run(quick):
    results = {}
    results['logical_controls'] = logical_controls.run()
    defect_image.check_residue()
    results['prefix'] = source.controls()
    results['factors'] = factor_sequence.run()
    results['cycles'] = source_controls.cycles()
    results['actual'] = [
        source_controls.actual(seed, D)
        for seed in (7, 27, 837799)
        for D in ((20,) if quick else (20, 32, 48))
    ]
    print(
        'complete prefixes, exact factor sequence, actual integers and cycles checked',
        flush=True,
    )

    finite = [field_lemma.run(D, 2 * D) for D in ((2, 3) if quick else (2, 3, 4))]
    if not quick:
        require(sum(r['total'] for r in finite) == 7371, 'full finite-field domain')
        require(
            sum(r['rank_two_cases'] for r in finite) == 4914,
            'all rank-two finite-field cases',
        )
    results['finite_field'] = finite
    results['characters'] = character.run(32 if quick else 80)
    periodic = results['characters']['periodic']
    require(
        periodic['odd_cokernel'] == 3, 'actual finite word has an odd pivot obstruction'
    )
    require(
        periodic['positive_prefix_seed'] == 26219, 'retained positive prefix realizer'
    )
    print(
        'coefficient characters and the bounded-source integer control checked',
        flush=True,
    )

    maxD = 20 if quick else 80
    results['degree_ramp'] = degree_update.run('ramp', maxD)
    results['degree_seed27'] = degree_update.run('seed27', 20 if quick else 48)
    results['degree_preconditioned'] = degree_update.run('ramp', maxD, True)
    for rows in (results['degree_ramp'], results['degree_preconditioned']):
        row = rows[-1]
        for witness in row['rows']:
            paid_at_least(witness, 16 if quick else 44)
    if not quick:
        require(
            results['degree_seed27'][-1]['pair_margin'] is None,
            'degree-48 actual seed retains its rank-one root image',
        )
    print(
        'primitive adjacent-degree extensions, inverse changes and image lifts checked',
        flush=True,
    )

    degrees = (20, 32) if quick else (20, 32, 48, 80, 128)
    results['source'] = [source.run('ramp', 4, D, 19 * D // 10 + 1) for D in degrees]
    results['persistent'] = [
        source.run('persistent', 1, D, 19 * D // 10 + 1, d=2)
        for D in ((32,) if quick else (32, 48, 80))
    ]
    results['cofactor'] = [cofactor_lift.run(D) for D in degrees]
    results['hermite'] = [hermite_rows.run(D) for D in degrees]
    smaller = (32,) if quick else (32, 48, 80)
    results['saturation'] = [
        saturation.run(kind, h, D, 19 * D // 10 + 1)
        for kind, h in (('ramp', 1), ('ramp', 4), ('persistent', 1))
        for D in smaller
    ]
    if not quick:
        row = next(r for r in results['saturation'] if r['h'] == 4 and r['D'] == 80)
        require(
            row['index_v2'] == 0 and row['odd_index_bits'] == 901,
            'degree-80 omitted integer-source index is odd and has 901 bits',
        )
    results['polynomial_basis'] = [
        polynomial_basis.run('ramp', 4, D, 19 * D // 10 + 1) for D in smaller
    ]
    results['cumulative'] = [cumulative.run(D) for D in smaller]
    results['contact'] = [contact_update.run('ramp', 4, D) for D in smaller]
    results['pencil'] = pencil_normal.run()
    require(
        results['pencil']['image_index_bits'] == 4902,
        'polynomial-image fixture determinant',
    )
    require(
        not results['pencil']['translated_first_toll_is_admissible'],
        'local-module translation does not preserve actual first toll',
    )
    print(
        'saturation, paid normal forms, cofactor lifts and source changes checked',
        flush=True,
    )

    results['decimated'] = [
        decimated_determinant.run(h, n)
        for h in (3, 4, 5)
        for n in ((4,) if quick else (4, 8, 12, 16, 20))
    ]
    results['moments'] = [
        moment_pair.run(n)
        for n in ((8, 32) if quick else (8, 12, 16, 20, 24, 32, 48, 64, 96, 128))
    ]
    results['products'] = [
        pole_products.run(h, kind, r)
        for h in (1, 4)
        for kind in ('pole', 'block')
        for r in ((2,) if quick else (2, 4, 8, 12))
    ]
    counter = cyclotomic_jets.independent_counterexample()
    require(counter['leading_unit'] == 364, 'independent modular counterexample unit')
    results['confluent_counterexample'] = counter
    print(
        'decimated, moment, product and confluent-divisor constructions checked',
        flush=True,
    )

    results['functional_transport'] = [
        functional_transport.transport(*spec) for spec in ((5, 10, 5, 0),) if quick
    ]
    if not quick:
        results['functional_transport'] = [
            functional_transport.transport(*spec)
            for spec in ((5, 10, 5, 0), (5, 20, 10, 0), (5, 20, 10, 2))
        ]
    results['fixed_seed'] = [
        functional_transport.fixed_seed(
            h, [3], [3, -2], [0, 5, 10, 20, 40], 'fixed rational pair'
        )
        for h in (4, 5)
    ]
    P, Q = functional_transport.source(5, 10, 5)[0]
    results['fixed_seed'].append(
        functional_transport.fixed_seed(
            5, P, Q, [0, 5, 10, 20, 40], 'literal source row'
        )
    )
    specs = (
        (4, 8, 4),
        (4, 16, 8),
        (4, 24, 12),
        (4, 32, 16),
        (5, 10, 5),
        (5, 20, 10),
        (5, 30, 15),
        (5, 40, 20),
    )
    results['monic_covariance'] = [
        two_point_pade.run(*spec) for spec in (specs[:1] if quick else specs)
    ]
    for h in (1, 3, 4, 5):
        two_point_pade.verify_covariance(h, 2 * h, h, multiplier=5)
    specs = (
        (5, 20, 6, 5, 0),
        (5, 20, 6, 5, 2),
        (5, 30, 11, 5, 0),
        (5, 30, 11, 5, 2),
        (5, 20, 1, 10, 0),
        (5, 30, 1, 15, 0),
        (5, 40, 1, 20, 0),
        (4, 24, 5, 8, 0),
    )
    results['weighted_images'] = [
        two_point_image.coupled(*spec) for spec in (specs[:1] if quick else specs)
    ]
    results['minimum_comparison'] = [
        image_compare.run(*spec)
        for spec in (
            ((5, 20, 10, 0),)
            if quick
            else (
                (5, 20, 10, 0),
                (5, 20, 10, 2),
                (5, 30, 15, 0),
                (5, 30, 15, 2),
                (5, 40, 20, 0),
                (5, 40, 20, 4),
            )
        )
    ]
    defect_specs = (
        ('ramp', 16, 12),
        ('ramp', 24, 18),
        ('ramp', 24, 23),
        ('defect', 16, 12),
        ('defect', 24, 18),
        ('thue_morse', 12, 9),
        ('thue_morse', 16, 12),
        ('thue_morse', 20, 15),
        ('thue_morse', 24, 18),
        ('thue_morse', 24, 23),
    )
    results['defect_images'] = [
        defect_image.run(*spec)
        for spec in (
            (('ramp', 8, 4), ('defect', 8, 4), ('thue_morse', 8, 4))
            if quick
            else defect_specs
        )
    ]
    if not quick:
        results['diagonal_defects'] = [
            defect_image.run(kind, n, n)
            for kind, n in sorted({(kind, n) for kind, n, _ in defect_specs})
        ]
    print(
        'functional transport, two-point covariance and actual-image controls checked',
        flush=True,
    )
    results['grid_controls'] = grid_checks.run(quick)
    return results


def main():
    args = evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    if args.quick:
        print(
            'QUICK: smaller degree ranges; field length 8 and large scalar/image cases omitted'
        )
    results = run(args.quick)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / ('quick.json' if args.quick else 'full.json')).write_text(
        json.dumps(results, indent=2) + '\n'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
