"""Exact finite evidence for fixed-source rigidity.

Checks NR peeling, periodic-defect certificates, actual source zeros,
source-variable jets, continued-fraction samples, tail identities, and
full-module normal forms with entire endpoint/denominator/content bills.
Checks saturated contact lattices, full-conductor parity selection,
fully paid quotient minima, strict corridors and solenoid obstructions.
The default also replays every binary word at L=4,5; --quick omits L=5.
Use --quotient-only for the contact, quotient and survivor checks alone.
Use --normal-gaps-only for the finite-field discrepancy and source gap checks.
Use --contact-transitions-only for integral frames and fully paid order changes.
Use --integer-intersections-only for CRT, backward and Newton source prices.
Use --windows-only for paid windows, native local images and guarded prices.
Uses integers, fractions and python-flint in the repository environment.
Run from the repository root with uv run --no-sync python followed by
this path. Runtime is typically a few minutes; no asymptotic supplier or
independent verification is claimed. Output is disposable.
"""

import json
import math
from pathlib import Path
from flint import fmpq_poly
from tools import evidence_parser
from util.checks import checker, require
from util import hankel_checks as attack
from util import source_roots as source
from util import kernel_interfaces as packet
from util import module_pairs as module
from util import binary_census as census
from util import moving_sources
from util import hankel_span as hs
from util import bordered_carries
from util import contact_lattice
from util import corridor_checks
from util import coset_optimizer_checks
from util import paid_quotient
from util import prescribed_lift
from util import solenoid_checks
from util import unit_contact
from util import normal_gaps
from util import contact_transitions
from util import integer_intersections
from util import window_certificates

BASE = Path(__file__).resolve().parent


def quotients():
    modules = [
        bordered_carries,
        corridor_checks,
        solenoid_checks,
        contact_lattice,
        unit_contact,
        paid_quotient,
        prescribed_lift,
        coset_optimizer_checks,
    ]
    records = {}
    for test_module in modules:
        test_module.main()
        name = test_module.__name__.rsplit('.', 1)[1]
        records[name] = json.loads((BASE / 'output' / f'{name}.json').read_text())
    expected = {
        'bordered_carries': {
            'cases': 264,
            'normal': 209,
            'unit_cases': 125,
            'module_comparisons': 47,
            'control_cycles': 4,
        },
        'contact_lattice': {
            'cases': 100,
            'rank_two_images': 79,
            'nonunit_index': 52,
            'improved_module': 74,
        },
        'unit_contact': {
            'cases': 672,
            'normal': 544,
            'unit_cases': 342,
            'full_conductor_passes': 342,
            'primitive_odd_content_passes': 342,
            'exact_coset_minima': 342,
        },
        'paid_quotient': {
            'exact_paid_primitive_minima': 342,
            'full_conductor_and_odd_content_passes': 342,
        },
    }
    for name, counts in expected.items():
        for key, value in counts.items():
            require(
                records[name]['summary'][key] == value,
                f'{name}: exact finite coverage for {key}',
            )
    require(len(records['prescribed_lift']) == 9, 'nine prescribed index-one lifts')
    require(
        len(records['coset_optimizer_checks']) == 150,
        '150 independent brute-force optimizer comparisons',
    )
    return records


def certificates():
    records = json.loads((BASE / 'assets/defect_period.json').read_text())
    require(len(records) == 14, 'fourteen retained invertible circulant inputs')
    for rec in records:
        L = rec['L']
        c0 = rec['c0']
        word = rec['word']
        require(len(word) == L and set(word) <= {'0', '1'}, 'binary period domain')
        F = fmpq_poly([c0 + int(x) for x in word])
        G = fmpq_poly([-1] + [0] * (L - 1) + [1])
        gcd, inv, _ = F.xgcd(G)
        require(gcd.degree() == 0, 'circulant invertibility')
        inv = inv / gcd[0]
        require(F * inv % G == fmpq_poly([1]), 'exact inverse certificate')
        d = int(inv.denom())
        nums = [int(x * d) for x in inv.coeffs()]
        require(math.gcd(d, *nums) == 1, 'minimal common inverse denominator')
        require(d == int(rec['denominator']), 'retained inverse denominator')
        require(d.bit_length() == rec['denominator_bits'], 'denominator bit length')
        if c0 == 0 and L in [512, 1024]:
            require(d > 8**L, 'finite rank-two radius obstruction')
    return len(records)


def modules():
    cases = []
    for p, q in [(3, 2), (9, 8), (243, 128), (2187, 2048)]:
        for M in [7, 8, 11, 12, 15, 16]:
            y, word = hs.orbit(1, p, q, M)
            cases.append(module.one(p, q, 1, word, y, 'fixed_positive_full_digits'))
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        for M in [7, 8, 11, 12, 15, 16]:
            word = [int('00101101'[i % 8]) for i in range(M)]
            y = packet.lift(word, p, q, c0)
            cases.append(
                module.one(p, q, p - q, word, y, 'positive_native_finite_lift')
            )
        for bit in [0, 1]:
            cases.append(
                module.one(p, q, p - q, [bit] * 12, [-bit] * 13, 'signed_fixed_source')
            )
    require(len(cases) == 48, 'module case coverage')
    require(
        sum(r['normal_hankel'] is True for r in cases) == 13, 'normal-order coverage'
    )
    return cases


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--no-census',
        action='store_true',
        help='Run the arithmetic controls without repeating the binary-word census.',
    )
    parser.add_argument(
        '--quotient-only',
        action='store_true',
        help='Run only contact-lattice, quotient and survivor checks.',
    )
    parser.add_argument(
        '--normal-gaps-only',
        action='store_true',
        help='Run only first-discrepancy and ordinary-source normal-order checks.',
    )
    parser.add_argument(
        '--contact-transitions-only',
        action='store_true',
        help='Run only integral contact transitions and their full source prices.',
    )
    parser.add_argument(
        '--windows-only',
        action='store_true',
        help='Run only full-price window, localized quotient and native image checks.',
    )
    parser.add_argument(
        '--integer-intersections-only',
        action='store_true',
        help='Run only full-source CRT, backward and Newton identities.',
    )
    args = parser.parse_args()
    (BASE / 'output').mkdir(exist_ok=True)
    if args.windows_only:
        window_certificates.main()
        return checker.finish()
    if args.integer_intersections_only:
        integer_intersections.main()
        print('Coverage: original-source integer intersection interfaces only')
        return checker.finish()
    if args.contact_transitions_only:
        contact_transitions.main()
        print('Coverage: integral contact transitions and full original prices only')
        return checker.finish()
    normal_gaps.main()
    if args.normal_gaps_only:
        print('Coverage: normal-order identities and source repetitions only')
        return checker.finish()
    contact_transitions.main()
    integer_intersections.main()
    window_certificates.main()
    quotient_records = quotients()
    if args.quotient_only:
        (BASE / 'output/quotient_results.json').write_text(
            json.dumps(quotient_records, indent=2) + '\n'
        )
        print('Coverage: contact, quotient and survivor checks; census omitted')
        return checker.finish()
    result = {
        'quotients': quotient_records,
        'circulants': certificates(),
        'nonroot': attack.nonroot_tests(),
        'periodic_defect': attack.periodic_defect_tests(),
        'quadratic_controls': attack.quadratic_positive_control(),
        'full_digit_controls': attack.full_digit_nonroot_control(),
        'jet': source.jets(),
        'symbolic_jet': source.symbolic_jet_root(),
        'primitive_forms': source.primitive_source_forms(),
        'denominator_chains': source.arithmetic_chains(),
        'denominator_thresholds': source.denominator_thresholds(),
        'continued_fraction': packet.cf_tests(),
        'variable_aspect': packet.variable_aspect(),
        'tail_rows': packet.tail_tests(),
        'module': modules(),
    }
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        for k in [4, 8, 13, 17, 24]:
            moving_sources.witness(p, q, c0, k)
    for a, b, cycle in [
        (3, -1, [5, 7]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]),
        (5, 1, [17, 43, 27]),
    ]:
        for x, y in zip(cycle, cycle[1:] + cycle[:1]):
            z = a * x + b
            while z % 2 == 0:
                z //= 2
            require(z == y, 'exact signed or quinary control cycle')
    require(
        len(result['continued_fraction']) == 236, 'continued-fraction test coverage'
    )
    require(len(result['tail_rows']) == 87, 'tail-row test coverage')
    result['census'] = []
    for L in [] if args.no_census else [4] if args.quick else [4, 5]:
        census.run(L)
        rec = json.loads((BASE / 'output' / f'pair_exhaust_{L}.json').read_text())
        expected = {
            4: [(65056, 223, 257), (65056, 234, 246), (65056, 223, 257)],
            5: [(1045838, 1583, 1155), (1045838, 1620, 1118), (1045838, 1583, 1155)],
        }[L]
        for tag, counts in zip(['9/8', '243/128', '2187/2048'], expected):
            r = rec['counts'][tag]
            require(
                (r['pair_rank2'], r['fallback_rank2'], r['low_lc']) == counts,
                f'exact finite census {L} {tag}',
            )
            require(
                r['high_lc_unresolved'] == 0, 'every high-complexity word certified'
            )
            require(sum(counts) == 1 << (4 * L), 'complete binary domain')
        result['census'].append(rec)
    (BASE / 'output/results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        'Coverage: arithmetic controls; census omitted'
        if args.no_census
        else 'Coverage: full finite domain'
        if not args.quick
        else 'Coverage: reduced; L=5 census omitted'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
