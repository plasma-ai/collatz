"""Exact finite evidence for the proportional-gap research construction.

Default coverage rebuilds sampled lattices through n=12, centered
determinants through n=20, derivative modules, bounded formal source
reductions, weighted escape lattices and the symbolic source connection.
It also rebuilds actual output images through order 64, regularized
odd-place factorials and the bounded image-height repairs.
The owning evidence page documents runtime and coverage of each suite.
--quick explicitly reduces the experimental ranges; --centered-only
selects the centered-grid and geometry obligations; --weighted-only
selects weighted descent, source connections and local arithmetic.
--image-only selects actual image and odd-place checks;
--image-repairs-only selects sparse, cofactor and near-node repairs.
--source-index-only selects complete index certificates, local multiplicity,
odd-saturated independent pairs and the real-slope witness.
--fixed-window-only selects null lifts, parameter barriers and reverse Pade checks.
--reverse-structure-only selects HP duality, exact contacts, full content and reciprocal barriers.
--gluing-only selects first-source ideals, exact dual fibers and Taylor-line costs.
--mixed-gluing-only selects coordinate divisors, mixed interpolation and integral prices.
--joint-completion-only selects complete joint modules, primitive evaluation kernels,
normalized real inverses, fixed-multiplier and directional-output checks.
--phase-polynomial-only selects exact finite phase rectangles, rational-parameter
polynomial identities, paid original-source witnesses and both controls.
--taylor-quotient-only selects paid first Taylor pairs and exact quotient tests.
--integral-selection-only selects denominators, fixed-cost coordinates and the full
finite integer degree-15 kernel; the full part takes about five to eight minutes.
--flat-lattice-only selects uniform row-bound tests, triangular-tail obstructions,
and a complete finite flat-lattice minimum certificate.
--covering-only selects homogeneous polynomial profiles, integral covering,
a complete minimum-class witness and the actual low-block derivative counterexample.
--real-selection-only selects real first-pair guards, separate theta conditions
and finite flat-output lattice certificates.
--odd-descent-only selects exact parity classes, affine obstructions and paid polynomial lifts.
--scalar-fibers-only selects exact scalar-deformation obstructions, integral
evaluation-fiber bounds and paid scalar-preserving repairs.
Arithmetic is exact Python/python-flint; no external inputs or writes.
No finite experiment is treated as an asymptotic norm theorem.
"""

from __future__ import annotations

from math import gcd

from flint import fmpq, fmpq_mat, fmpz
from util import (
    affine_norm,
    asymmetric_checks,
    centered_checks,
    completion_checks,
    compression,
    content,
    core,
    covering_checks,
    covolume_checks,
    derivative_checks,
    escape_checks,
    fixed_window_checks,
    flat_lattice_checks,
    gauges,
    gluing_checks,
    image_checks,
    image_repairs,
    integral_selection_checks,
    mixed_gluing_checks,
    odd_ancillary,
    odd_descent_checks,
    packet,
    phase_polynomial_checks,
    real_selection_checks,
    rectangular,
    repair_checks,
    reverse_structure_checks,
    scalar_checks,
    scalar_fibers_checks,
    small_minors,
    source_index_checks,
    taylor_quotient_checks,
    translation,
    weighted_checks,
)

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def G(i: int) -> int:
    block, phase = divmod(i, 10)
    return (
        15 * block * block
        + (36 + 3 * phase) * block
        + (0, 4, 8, 12, 17, 22, 27, 33, 39, 45)[phase]
    )


def check_normalization(checker: Checker) -> None:
    S = lambda i: i * (i + 19) // 2
    for i in range(-40, 80):
        require(G(i + 1) - G(i) == (3 * (11 + i) + 9) // 10, 'clock difference')
        for j in range(8):
            require(
                G(i + 10 * j) == G(i) + G(10 * j) + 3 * i * j, 'G bilinear identity'
            )
            require(
                S(i + 10 * j) == S(i) + S(10 * j) + 10 * i * j, 'S bilinear identity'
            )
    checker.check('clock formulas, including auxiliary negative indices', True)
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        for bits in (64, 512, 2048):
            checker.check(
                f'a={a},eta={eta},bits={bits}: independent bank residues',
                core.bank(a, eta, 10, bits) == core.bank_series(a, eta, 10, bits),
            )
        ok, runs = core.check_bank(a, eta, 10, 3000, 60)
        checker.check(f'a={a},eta={eta}: odd bank reset congruences', ok and runs >= 50)
        aa, bb = core.sequence(a, eta, 10, 225)
        q, nu = fmpq(a, 2), fmpq(a**10, 2**13)
        for i in range(20):
            for j in range(8):
                multiplier = q ** (10 + i) / fmpq(2) ** content.gaps(i)
                require(
                    aa[i + 1 + 10 * j] == multiplier * nu**j * aa[i + 10 * j],
                    'homogeneous row displacement',
                )
                require(
                    bb[i + 1 + 10 * j]
                    == multiplier * nu**j * bb[i + 10 * j]
                    + eta
                    - eta * fmpq(2) ** (-content.gaps(i)) * fmpq(8) ** (-j),
                    'source row displacement',
                )
        coeffs = content.factors(a, 1)
        for m in range(210, 220):
            source = lambda t: (
                bb[t] - q ** (10 * t + 45) * fmpq(2) ** (-3 * t - 21) * bb[t - 10]
            )
            require(
                sum(c * source(m - 10 * r) for r, c in enumerate(coeffs)) == 0,
                'twenty-mode source annihilation',
            )
        checker.check(f'a={a},eta={eta}: two source identities', True)
    for a, eta, depth, gap, bank in ((3, -1, 2, 1, 1), (5, 1, 2, 3, 1)):
        require((2**depth * bank - eta) % (a - 2) == 0, 'integer cyclic chart')
        values = [fmpq(2**depth * bank)]
        for _ in range(60):
            values.append(
                (fmpq(a, 2) ** depth * values[-1] + eta * (2**gap - 1)) / 2**gap
            )
        require(values == [fmpq(4)] * 61, 'cyclic reset value')
        for n in range(2, 6):
            require(
                fmpq_mat(
                    [[values[i + 10 * j] for j in range(n)] for i in range(n)]
                ).det()
                == 0,
                'cyclic root of minor',
            )
        checker.check(f'a={a},eta={eta}: cyclic control bank', True)
    results = content.tests()
    checker.check('all thirty content-operator specializations', len(results) == 30)


def check_counterexamples(checker: Checker) -> None:
    prime = 50857
    aa, bb = core.sequence(3, 1, 10, 55)
    for n, expected in zip(range(2, 7), ((0, 1), (1, 3), (2, 6), (2, 10), (3, 15))):
        poly, divisor, _ = core.det_poly(
            list(range(n)), [10 * j for j in range(n)], 3, 1, 10
        )
        checker.check(
            f'n={n}: incomplete Vandermonde content',
            (
                core.vp(divisor, prime),
                core.vp(poly[-1], prime) + core.vp(divisor, prime),
            )
            == expected,
        )
        if n == 2:
            checker.check('primitive constant prime witness', poly[0] % prime == 1107)
    determinant = fmpq_mat(
        [[bb[i + 10 * j] for j in range(3)] for i in (0, 1, 4)]
    ).det()
    checker.check(
        'source rank-three residue witness',
        int(determinant.numerator)
        * pow(int(determinant.denominator), -1, prime)
        % prime
        == 39803,
    )
    am = fmpq_mat([[aa[i + 10 * j] for j in range(4)] for i in range(4)])
    bm = fmpq_mat([[bb[i + 10 * j] for j in range(4)] for i in range(4)])
    transform = fmpq_mat([[1, -1, 1, -1], [0, 1, -2, 3], [0, 0, 1, -3], [0, 0, 0, 1]])
    checker.check(
        'within-span primitive invariance witness',
        gauges.normalized_poly(am, bm)
        == gauges.normalized_poly(am * transform, bm * transform),
    )
    subsets = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    before = [translation.monic_coefficients(2, columns, 0) for columns in subsets]
    after = [translation.monic_coefficients(2, columns, 1) for columns in subsets]
    checker.check('shift witness original rank', translation.rank(before) == 3)
    checker.check(
        'shift witness incompatible joined rank',
        translation.rank([row + shifted for row, shifted in zip(before, after)]) == 5,
    )
    checker.check(
        'first packet cancellation at n=2,3',
        all(packet.packet(n, list(range(n)))[1] is None for n in (2, 3)),
    )
    for n, power in ((3, 20), (5, 100)):
        rows = [[1 << power] + [0] * n]
        for j in range(1, n + 1):
            row = [0] * (n + 1)
            row[0], row[j] = -1, 1
            rows.append(row)
        checker.check(
            f'n={n}: volume countermodel index', abs(fmpq_mat(rows).det()) == 1 << power
        )


def check_repairs(checker: Checker, quick: bool) -> None:
    for n, dense, spaced in (
        ((4, -5, -165),) if quick else ((4, -5, -165), (12, -319, -4910))
    ):
        for stride, expected in ((1, dense), (10, spaced)):
            measured = core.measure(list(range(n)), [stride * j for j in range(n)])
            checker.check(
                f'n={n},stride={stride}: grid margin',
                measured['V'] - measured['H'] == expected,
            )
    orders = (3, 4, 5, 6) if quick else (3, 4, 5, 6, 8)
    for n, expected in zip(orders, (-48, -156, -330, -506, -1051)):
        case = small_minors.one(n, 10)
        checker.check(
            f'n={n}: extra-column primitive margin',
            min(row['margin'] for row in case['basis']) == expected,
        )
        checker.check(f'n={n}: extra-column gcd', case['total_gcd_degree'] == 0)
    for numerator, denominator, expected in (
        (-1, 1, -4959),
        (1, 2, -3171),
        (1, 1, -1471),
        (3, 2, -3267),
        (2, 1, -3839),
    ):
        n = 4 if quick else 8
        case = gauges.gauge(n, numerator, denominator)
        checker.check(
            f'n={n},t={numerator}/{denominator}: gauge margin',
            case['margin'] < 0 if quick else case['margin'] / denominator == expected,
        )
    orders = (3, 4, 6) if quick else (3, 4, 6, 8, 10, 12)
    for n, expected in zip(orders, (-2236, -6475, -26051, -66610, -135835, -241349)):
        case = compression.measure(n)
        checker.check(
            f'n={n}: linear compression margin',
            max(row['margin'] for row in case['candidates'] if 'margin' in row)
            == expected,
        )


def check_cosets(checker: Checker, quick: bool) -> None:
    for n in (4, 6) if quick else (4, 6, 8, 10, 12):
        case = rectangular.measure(n, 'sample')
        require(case['rank'] == n + 1, 'sampled coefficient rank')
        lower, extra = packet.packet(n, list(range(n)))
        later, _ = packet.packet(n, list(range(n - 1)) + [n])
        require(extra is not None and lower + extra < later, 'first packet separation')
        K = case['K']
        rho = fmpz(core.bank(3, 1, 10, K + extra + 1))
        odd = []
        for row in case['basis']:
            poly = [int(value, 16) for value in row['coefficients_hex']]
            require(gcd(*poly) == 1, 'full primitive division')
            order = K + extra - row['content_v2']
            modulus = fmpz(1) << (order + 1)
            value = fmpz(0)
            for coefficient in reversed(poly):
                value = (value * rho + coefficient) % modulus
            require(value % (fmpz(1) << order) == 0, 'aligned value divisibility')
            if value:
                odd.append((order, row['H'], order - row['H']))
        checker.check(
            f'n={n}: nonempty short odd coset',
            bool(odd) and max(row[2] for row in odd) > 0,
        )
        checker.check(
            f'n={n}: positive certified sampled basis margins', case['min_margin'] > 0
        )
        print(
            f'finite odd-coset witness n={n}, generators={case["count"]}, K={K}, extra={extra}, next_gap={later - lower}, best(V,H,margin)={max(odd, key=lambda row: row[2])}',
            flush=True,
        )


def main() -> int:
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--scalar-fibers-only',
        action='store_true',
        help='select scalar deformation, finite output obstructions, integral fibers and paid repairs',
    )
    parser.add_argument(
        '--centered-only',
        action='store_true',
        help='run the centered-grid, geometry and source-reduction checks only',
    )
    parser.add_argument(
        '--auxiliary-only',
        action='store_true',
        help='select affine norms, mixed Taylor values and derivative-module checks',
    )
    parser.add_argument(
        '--repairs-only',
        action='store_true',
        help='select the field, q-filter, formal-reduction and local-index first tests',
    )
    parser.add_argument(
        '--escape-only',
        action='store_true',
        help='select Newton corrections, residue escape and rational-normalization evidence',
    )
    parser.add_argument(
        '--weighted-only',
        action='store_true',
        help='select weighted descent, exact Gram certificates, source connections and local arithmetic',
    )
    parser.add_argument(
        '--image-only',
        action='store_true',
        help='select actual output images, odd-place factorials and source-dependent countermodels',
    )
    parser.add_argument(
        '--source-index-only',
        action='store_true',
        help='select source-index certificates, multiplicity, odd saturation and real slope',
    )
    parser.add_argument(
        '--image-repairs-only',
        action='store_true',
        help='select bounded sparse, cofactor and paid near-node repairs',
    )
    parser.add_argument(
        '--fixed-window-only',
        action='store_true',
        help='select complete fixed-window and reverse contact evidence',
    )
    parser.add_argument(
        '--reverse-structure-only',
        action='store_true',
        help='select exact reverse values, cofactor content, adjacent pairs and reciprocal barriers',
    )
    parser.add_argument(
        '--asymmetric-only',
        action='store_true',
        help='select asymmetric scales, source quotients, minor ideals and the explicit finite pair',
    )
    parser.add_argument(
        '--covolume-only',
        action='store_true',
        help='select the exact residual-module and covolume checks',
    )
    parser.add_argument(
        '--quotient-h36',
        action='store_true',
        help='rebuild the finite h36 quotient certificate, at most 70 passes',
    )
    parser.add_argument(
        '--arch-modes-only',
        action='store_true',
        help='run 90-digit diagnostics of the three-mode frame; no theorem certification',
    )
    parser.add_argument(
        '--dual-source-h',
        type=int,
        choices=(12, 24),
        help='reconstruct the exact finite dual source-component test at h12 or h24',
    )
    parser.add_argument(
        '--gluing-only',
        action='store_true',
        help='select source moment ideals, integral dual gluing and Taylor-line checks',
    )
    parser.add_argument(
        '--gluing-part',
        choices=('all', 'moments', 'fibers', 'shears', 'heights'),
        default='all',
        help='with --gluing-only, select one explicit finite subdomain',
    )
    parser.add_argument(
        '--mixed-gluing-only',
        action='store_true',
        help='select actual mixed-source graph, coordinate divisors and paid interpolation checks',
    )
    parser.add_argument(
        '--mixed-gluing-part',
        choices=(
            'all',
            'algebra',
            'divisors',
            'fibers',
            'lines',
            'matrix',
            'jets',
            'bezout',
        ),
        default='all',
        help='with --mixed-gluing-only, select one stated finite subdomain',
    )
    parser.add_argument(
        '--joint-completion-only',
        action='store_true',
        help='select exact integral joint completion and output escape evidence',
    )
    parser.add_argument(
        '--joint-completion-part',
        choices=('all', 'multipliers', 'degree', 'real', 'joint', 'kernel', 'slab'),
        default='all',
        help='with --joint-completion-only, select one explicit finite subdomain',
    )
    parser.add_argument(
        '--scalar-output-only',
        action='store_true',
        help='exact scalar quotient, cyclic and content checks',
    )
    parser.add_argument(
        '--scalar-output-part',
        choices=('all', 'algebra', 'content', 'cyclic', 'profiles', 'joint'),
        default='all',
    )
    parser.add_argument(
        '--phase-polynomial-only',
        action='store_true',
        help='exact phase rectangles and paid polynomial source witnesses',
    )
    parser.add_argument(
        '--odd-descent-only',
        action='store_true',
        help='exact odd-class values, polynomial parity obstruction and paid repairs',
    )
    parser.add_argument(
        '--odd-ancillary-only',
        action='store_true',
        help='exact contiguity and Taylor first tests',
    )
    parser.add_argument(
        '--taylor-quotient-only',
        action='store_true',
        help='paid Taylor outputs, source-null relations and complete quotient first tests',
    )
    parser.add_argument(
        '--taylor-quotient-part',
        choices=('all', 'algebra', 'geometry'),
        default='all',
        help='select one explicitly limited part of the Taylor-quotient suite',
    )
    parser.add_argument(
        '--real-selection-only',
        action='store_true',
        help='real first pairs, two-theta obstructions and flat-output certificates',
    )
    parser.add_argument(
        '--real-selection-part',
        choices=('all', 'analytic', 'pade', 'flat', 'profiles'),
        default='all',
        help='select one finite subdomain of the real-selection suite',
    )
    parser.add_argument(
        '--integral-selection-only',
        action='store_true',
        help='denominator obstruction, coordinate chart and full finite integral kernel',
    )
    parser.add_argument(
        '--integral-selection-part',
        choices=('all', 'algebra', 'coordinate', 'affine', 'kernel'),
        default='all',
    )
    parser.add_argument(
        '--flat-lattice-only',
        action='store_true',
        help='select complete flat-lattice, coefficient-bound and triangular-tail checks',
    )
    parser.add_argument(
        '--covering-only',
        action='store_true',
        help='select homogeneous spanning, minimum-class and derivative checks',
    )
    args = parser.parse_args()
    if args.integral_selection_part != 'all' and not args.integral_selection_only:
        parser.error('--integral-selection-part requires --integral-selection-only')
    if args.real_selection_part != 'all' and not args.real_selection_only:
        parser.error('--real-selection-part requires --real-selection-only')
    if args.taylor_quotient_part != 'all' and not args.taylor_quotient_only:
        parser.error('--taylor-quotient-part requires --taylor-quotient-only')
    if args.scalar_output_part != 'all' and not args.scalar_output_only:
        parser.error('--scalar-output-part requires --scalar-output-only')
    if args.joint_completion_part != 'all' and not args.joint_completion_only:
        parser.error('--joint-completion-part requires --joint-completion-only')
    if args.mixed_gluing_part != 'all' and not args.mixed_gluing_only:
        parser.error('--mixed-gluing-part requires --mixed-gluing-only')
    if args.gluing_part != 'all' and not args.gluing_only:
        parser.error('--gluing-part requires --gluing-only')
    if (
        args.quick
        and not args.source_index_only
        and not args.fixed_window_only
        and not args.reverse_structure_only
        and not args.asymmetric_only
        and not args.covolume_only
        and not args.quotient_h36
        and not args.arch_modes_only
        and not args.dual_source_h
        and not args.gluing_only
        and not args.mixed_gluing_only
        and not args.joint_completion_only
        and not args.scalar_output_only
        and not args.phase_polynomial_only
        and not args.taylor_quotient_only
        and not args.real_selection_only
        and not args.integral_selection_only
        and not args.flat_lattice_only
        and not args.covering_only
    ):
        print(
            'REDUCED COVERAGE: old norm orders at most six; old centered orders at most eight; '
            'affine order at most five; derivative modules at degree four; '
            'no order-twenty auxiliary determinants or critical-pair repairs; field order at most two; new Newton/residue order at most four; new image h at most two; no coefficient-kernel LLL; weighted Gram order four, centered/coupled/zero-output order two, with all-order symbolic coverage retained. Reverse-structure checks limit sparse/aligned orders to 2,3, window depth to 3 and cofactor orders to 24; q=32,40 final outputs are omitted.'
        )
    checker = Checker()
    try:
        if args.covering_only:
            print(
                'SELECTED COVERAGE: finite homogeneous profiles and paid original inputs; no cofinal height theorem.'
            )
            if args.quick:
                print('REDUCED COVERAGE: omit the four h12 coefficient matrices only.')
            covering_checks.run(checker, args.quick)
            return checker.finish()
        if args.flat_lattice_only:
            print(
                'SELECTED COVERAGE: flat lattices and tail obstructions; cofinal supplier remains open.'
            )
            flat_lattice_checks.run(checker, args.quick)
            return checker.finish()
        if args.integral_selection_only:
            print(
                'SELECTED COVERAGE: exact integral selection; cofinal height supplier remains open.'
            )
            integral_selection_checks.run(
                checker, args.quick, args.integral_selection_part
            )
            return checker.finish()
        if args.real_selection_only:
            print(
                'SELECTED COVERAGE: real guards, two-theta conditions and flat outputs; no uniform supplier.'
            )
            real_selection_checks.run(checker, args.quick, args.real_selection_part)
            return checker.finish()
        if args.taylor_quotient_only:
            print(
                'SELECTED COVERAGE: exact Taylor, source-null and original quotient tests; no cofinal selection inference. Part: '
                + args.taylor_quotient_part
            )
            taylor_quotient_checks.run(checker, args.taylor_quotient_part)
            return checker.finish()
        if args.odd_ancillary_only:
            print(
                'SELECTED COVERAGE: finite contiguity and Taylor tests; no cofinal escape inference.'
            )
            odd_ancillary.run(checker)
            return checker.finish()
        if args.odd_descent_only:
            print(
                'SELECTED COVERAGE: exact odd-class certificates and full finite polynomial costs; the cofinal height supplier remains open.'
            )
            odd_descent_checks.run(checker, args.quick)
            return checker.finish()
        if args.scalar_fibers_only:
            print(
                'SELECTED COVERAGE: exact finite scalar deformation and integral fibers; no cofinal scalar escape.'
            )
            scalar_fibers_checks.run(checker, args.quick)
            return checker.finish()
        if args.phase_polynomial_only:
            print(
                'SELECTED COVERAGE: exact finite phase and polynomial witnesses; no cofinal scalar escape.'
            )
            phase_polynomial_checks.run(checker, args.quick)
            return checker.finish()
        if args.scalar_output_only:
            print(
                'SELECTED COVERAGE: exact actual scalar sources and content; no cofinal shape conclusion.'
            )
            if args.quick:
                print(
                    'REDUCED COVERAGE: omit only h12 quotient profile and slab checks.'
                )
            scalar_checks.run(checker, args.quick, args.scalar_output_part)
            return checker.finish()
        if args.joint_completion_only:
            print(
                'SELECTED COVERAGE: exact finite all-prime source completion and output tests; no cofinal Q55 inference.'
            )
            if args.quick:
                print(
                    'REDUCED COVERAGE: omit h12 slab test only; all joint, kernel and control cases retained.'
                )
            completion_checks.run(checker, args.quick, args.joint_completion_part)
            return checker.finish()
        if args.mixed_gluing_only:
            print(
                'SELECTED COVERAGE: exact mixed-source identities and complete finite arithmetic prices; no cofinal Q55 inference.'
            )
            if args.quick:
                print(
                    'REDUCED COVERAGE: omit h12 divisor, fiber and line-cost cases; algebra, both controls and every matrix repair remain.'
                )
            mixed_gluing_checks.run(checker, args.quick, args.mixed_gluing_part)
            return checker.finish()
        if args.gluing_only:
            print(
                'SELECTED COVERAGE: exact source ideals, arithmetic dual cosets and Taylor-line first tests. No cofinal inference from finite tables.'
            )
            if args.quick:
                print(
                    'REDUCED COVERAGE: omit h12 fibers and cuts, a3 pair-height tables and h24 transfer tests; all moment and Taylor tests remain.'
                )
            gluing_checks.run(checker, args.quick, args.gluing_part)
            return checker.finish()
        if args.dual_source_h:
            from util.covolume_dual import run as dual_run

            print(
                'SELECTED COVERAGE: exact finite dual source coefficients in the original Euclidean metric. No asymptotic forcing claim.'
            )
            dual_run(args.dual_source_h, 3, 50)
            checker.check('55 exact dual vectors with nonzero B components', True)
            return checker.finish()
        if args.covolume_only:
            print(
                'SELECTED COVERAGE: exact determinant, residual-module, local-index and actual-image checks. Quick does not reduce this suite. No asymptotic inference from finite tests.'
            )
            covolume_checks.run(checker)
            return checker.finish()
        if args.quotient_h36:
            import json

            from util.asymmetric_quotient import run as quotient_run

            print(
                'SELECTED COVERAGE: finite h36 certificate only, with all integer lifting and height costs. No cofinal inference.'
            )
            result = quotient_run(36, 3, True, passes=70)
            print(json.dumps(result))
            checker.check(
                'h36 complete value-height margin at least two bits',
                result['certified_margin'] >= 2,
            )
            return checker.finish()
        if args.arch_modes_only:
            from util.covolume_arch import run as arch_run

            print(
                'NUMERICAL DIAGNOSTICS ONLY: all twenty embeddings at 90 digits, h12,24,48. No interval certificate or Q55 bound.'
            )
            arch_run()
            print('Diagnostics completed; no mathematical claim certified.')
            return 0
        if args.asymmetric_only:
            print(
                'SELECTED COVERAGE: asymmetric sources, integral source quotient, minor-ideal failures, Bezout identities and the retained positive pair.'
            )
            if args.quick:
                print(
                    'REDUCED COVERAGE: transfers through h12; quotient reductions h6 only; no canonical covolume or individual-content scan. All exact minor counterexamples, local identities and the retained pair remain included.'
                )
            asymmetric_checks.run(checker, args.quick)
            return checker.finish()
        if args.reverse_structure_only:
            print(
                'SELECTED COVERAGE: HP duality, original reverse values, all cofactor content, adjacent pairs and reciprocal barriers.'
            )
            if args.quick:
                print(
                    'REDUCED COVERAGE: sparse/aligned orders 2,3; windows at h=3; symbolic and specialized cofactor orders at most 24; no q=32,40 final outputs. All 73 contact identities, five pairs, 22 reciprocal witnesses, 12 reciprocal endpoints and 444-case scan retained.'
                )
            reverse_structure_checks.run(checker, args.quick)
            return checker.finish()
        if args.fixed_window_only:
            print(
                'SELECTED COVERAGE: all fixed-window witnesses, null interfaces and reverse contact repairs; quick does not reduce this suite.'
            )
            fixed_window_checks.run(checker)
            return checker.finish()
        if args.source_index_only:
            print(
                'SELECTED COVERAGE: complete source indices, local multiplicity, odd saturation and real slope.'
            )
            if args.quick:
                print(
                    'REDUCED INDEX COVERAGE: index orders 1, 2, 4; control order 2; least orders through 3; collision witness order 1. All 6000 local cases, 1440 transform cases and saved pairs remain included.'
                )
            source_index_checks.run(checker, args.quick)
            return checker.finish()
        if args.image_repairs_only:
            print(
                'SELECTED COVERAGE: sparse centered, cofactor and paid near-node repairs.'
            )
            if args.quick:
                print(
                    'REDUCED REPAIR COVERAGE: cofactor and near-node orders at most two; both sparse orders retained.'
                )
            image_repairs.run(checker, args.quick)
            return checker.finish()
        if args.image_only:
            print(
                'SELECTED COVERAGE: actual source image, odd-place factorials and countermodels.'
            )
            if args.quick:
                print(
                    'REDUCED IMAGE COVERAGE: image orders at most ten; no first-factorial-jump modular tests. Canonical content, symbolic minor, countermodels and controls retained.'
                )
            image_checks.run(checker, args.quick)
            return checker.finish()
        if args.weighted_only:
            print(
                'SELECTED COVERAGE: weighted descent, source connection and local arithmetic.'
            )
            if args.quick:
                print(
                    'REDUCED WEIGHTED COVERAGE: Gram order four only; Smith order three; centered order two; coupled degree two; zero-output order two. All saved witnesses and all-order symbolic comparisons remain included.'
                )
            weighted_checks.run(checker, args.quick)
            return checker.finish()
        if args.escape_only:
            print(
                'SELECTED COVERAGE: Newton corrections, residue escape and rational images.'
            )
            escape_checks.run(checker, args.quick)
            return checker.finish()
        if args.repairs_only:
            print(
                'SELECTED COVERAGE: auxiliary construction repairs and countermodels.'
            )
        elif args.auxiliary_only:
            print(
                'SELECTED COVERAGE: affine norms, partial Taylor values and derivative modules.'
            )
        elif args.centered_only:
            print('SELECTED COVERAGE: centered-grid and coset-geometry obligations.')
        else:
            check_normalization(checker)
            check_counterexamples(checker)
            check_repairs(checker, args.quick)
            check_cosets(checker, args.quick)
            escape_checks.run(checker, args.quick)
            weighted_checks.run(checker, args.quick)
            image_checks.run(checker, args.quick)
            image_repairs.run(checker, args.quick)
            source_index_checks.run(checker, args.quick)
            fixed_window_checks.run(checker)
            reverse_structure_checks.run(checker, args.quick)
            asymmetric_checks.run(checker, args.quick)
            covolume_checks.run(checker)
            gluing_checks.run(checker, args.quick)
            mixed_gluing_checks.run(checker, args.quick)
            completion_checks.run(checker, args.quick)
            scalar_checks.run(checker, args.quick)
            phase_polynomial_checks.run(checker, args.quick)
            scalar_fibers_checks.run(checker, args.quick)
            odd_descent_checks.run(checker, args.quick)
            odd_ancillary.run(checker)
            taylor_quotient_checks.run(checker)
            real_selection_checks.run(checker, args.quick)
            integral_selection_checks.run(checker, args.quick)
            flat_lattice_checks.run(checker, args.quick)
            covering_checks.run(checker, args.quick)
        if not args.auxiliary_only and not args.repairs_only:
            centered_checks.run(checker, args.quick)
        if not args.centered_only and not args.repairs_only:
            affine_norm.run(checker, args.quick)
            derivative_checks.run(checker, args.quick)
        if not args.centered_only and not args.auxiliary_only:
            repair_checks.run(checker, args.quick)
    except (ValueError, ArithmeticError) as exc:
        checker.check('exact finite obligations', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
