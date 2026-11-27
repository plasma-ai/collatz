"""Exact evidence for restricted orbit descent and its remaining coverage gap.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/main.py

The full computation normally takes seconds to a few minutes. --quick runs
the same check: the finite ranges are small and form one declared subject.
Uses exact integers and fractions, no external inputs or cached successes.
Checks the phase codes, rational image repair, eight prefix rows, the
four complete dyadic backward trees, every smaller source in the n=3487
counterexample, six finite arithmetic-residue ranges, the specified finite
moving-target ranges and two-context affine models, and moving-filter controls.
Also checks ternary source refinement, fixed-source shadow certificates,
one-point resets and the shifted pole-strip identities.
Recomputes the simultaneous F/F-squared graph, guarded prefix substitution,
two-context varying-slope recodings, inverse-price telescopes and excursions,
finite window controls, and the finite all-inverse-depth source reduction.
Also checks finite affine transport, guarded periodic-constant payment,
the complete zero-guard optimum and an all-depth unpaid finite endpoint.
Infinite claims rely on the accompanying proofs, not these finite histories.
"""

import itertools
import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from util import arithmetic_prefix, dyadic_prefix, literal_checks, moving_target
from util import paired_repair, positive_limit, profile_context, zero_offsets
from util import future_context
from util import mixed_variable_clock, variable_clock
from util import adaptive_affine_game, restricted_affine_game
from util import residue_clock_cycles, residue_clock_graph
from util import shadow_transport, source_refinement, source_repairs
from util import coverage_checks
from util import payment_checks
from util.exact import T, carries, carry, coeffs, residue, rounded_n


def prefix_identities():
    """Symbolic affine identities, full-cylinder integrality, literal witnesses."""
    rows = (
        ((4,), 2, 51, -93, 64, '1110', None),
        ((4,), 3, 51, -93, 64, '1011', None),
        ((5,), 3, 459, -277, 512, '11', None),
        ((5,), 2, 544, -1081, 729, '1111111010100110', (601, 729)),
        ((6,), 3, 68, -77, 81, '11111101011001', (19, 81)),
        ((6, 2), 3, 459, -373, 512, '110111', None),
        ((5, 2), 2, 68, -109, 81, '1111101011110010', (29, 81)),
        ((5, 2), 2, 544, -1017, 729, '1111110101011110010', (558, 729)),
    )
    for depths, e, num, const, den, output, odd_mod in rows:
        incoming = tuple(b for d in depths for b in [1] * d + [0])
        word = tuple(map(int, output))
        k, a, length, weight = len(incoming), sum(incoming), len(word), sum(word)
        slope, beta = Fraction(num, den), Fraction(const, den)
        target_slope = Fraction(17 * 3 ** a, 2 ** (k + 5))
        target_beta = Fraction(17 * carry(incoming), 2 ** (k + 5)) - Fraction(75 if e == 2 else 55, 32)
        if (3 ** weight * slope != 2 ** length * target_slope
                or 3 ** weight * beta + carry(word) != 2 ** length * target_beta):
            raise RuntimeError(('prefix affine identity', depths, e))
        full = incoming + tuple([1] * e + [0, 1, 1, 0])
        r, modulus = residue(full), 2 ** len(full)
        if odd_mod is None:
            if ((slope * modulus).denominator != 1
                    or (slope * r + beta).denominator != 1):
                raise RuntimeError(('full parity cylinder', depths, e))
        else:
            if (num * odd_mod[0] + const) % den != 0:
                raise RuntimeError(('odd residue', depths, e))
        lower = 2 ** depths[0] - 1
        if not 0 < slope < 1 or beta >= 0 or slope * lower + beta <= 0:
            raise RuntimeError(('source positivity', depths, e))
        for tail in itertools.product((2, 3), repeat=6):
            tape = depths + (e,) + tail
            xs = literal_checks.chain(tape, odd_mod)
            n = xs[0]
            m = slope * n + beta
            if m.denominator != 1 or not 0 < m < n:
                raise RuntimeError(('ordinary prefix source', depths, e))
            endpoint, seen = literal_checks.iterate(int(m), length)
            target = literal_checks.values(xs[len(depths)], e, 'B')
            if endpoint != target or seen != output:
                raise RuntimeError(('literal prefix', depths, e))
    return len(rows)


def finite_algebra():
    words = [tuple(map(int, w)) for w in ('1100', '1001', '0101', '0011')]
    if list(map(carry, words)) != [5, 11, 14, 20]:
        raise RuntimeError('nonlinear carry rectangle')
    if tuple(w[2] for w in words) != (0, 0, 0, 1):
        raise RuntimeError('nonlinear output bit')
    if (min(carries(7, 5)), max(carries(7, 5))) != (211, 844):
        raise RuntimeError('seven-step carry extrema')
    for degree in (1, 2, 3, 8, 16, 45, 64):
        for rho in (Fraction(1, 1000), Fraction(1, 8), Fraction(17, 32), Fraction(999, 1000)):
            polynomial = coeffs(degree, rounded_n(rho, degree))
            value = sum(a * Fraction(243, 128) ** i for i, a in enumerate(polynomial))
            if abs(value - rho) > Fraction(115, 2 * 128 ** degree):
                raise RuntimeError('positive-limit approximation bound')
    return True


def future_context_checks():
    """The two finite bases in the arbitrary-context reduction of L4508."""
    three, four = future_context.run(3), future_context.run(4)
    expected = {
        5: [16, 18, 32, 128, 144, 146, 160, 256, 272, 274, 288, 384, 400, 402, 416],
        7: [62, 96, 112, 128, 190, 224, 240, 256, 318, 352, 368, 384, 446, 480, 496],
        10: [16, 50, 112, 126, 128, 144, 178, 240, 254, 256, 272, 306, 368, 382, 384, 400, 434, 496, 510],
    }
    if (three['complete_domains'] != 49 or four['complete_domains'] != 49
            or any(t % 8 for t, _ in four['integrality_candidates'])
            or {c: [t // 8 for t, cc in four['integrality_candidates'] if cc == c]
                for c in expected} != expected):
        raise RuntimeError('four-context denominator-removal certificate')
    if [a['slope'] for a in three['records']] != ['17/32', '13/16']:
        raise RuntimeError('complete three-context recoding list')
    for rec in three['records']:
        wanted = ({2: '-75/32', 3: '-55/32'} if rec['slope'] == '17/32'
                  else {2: '-15/16', 3: '-11/16'})
        if rec['beta'] != [wanted[s[0]] for s in three['states']]:
            raise RuntimeError('statewise recoding offsets')
    return True


def residue_clock_checks():
    """The complete finite reductions proving L4510, with scoped controls."""
    cycles = residue_clock_cycles.run()
    if ((cycles['lower'], cycles['upper']) != (22, 5660055)
            or cycles['cycles'] != [dict(numerators=[95, 133, 190], period=3,
                                         odds=2, integral=True)]):
        raise RuntimeError('complete modulo-nineteen periodic-offset graph')
    strict = residue_clock_graph.run(31)
    equal = residue_clock_graph.run(32)
    fives = [(5, -5), (8, -56), (9, -19), (18, -10),
             (21, -7), (24, -112), (27, -28), (32, -5)]
    if (strict['vertices'] != 651 or strict['edges'] != 0
            or equal['vertices'] != 768 or equal['edges'] != 1
            or equal['depth5_candidates'] != fives
            or equal['live_vertices'] != [((32, -5), (32, -5))]
            or equal['period18_vertices'] != 1):
        raise RuntimeError('complete arbitrary-clock arithmetic-state graph')
    for row in equal['witnesses'][0]:
        if row['words'] != {'(2, 2)': '110', '(2, 5)': '110111',
                            '(5, 2)': '110', '(5, 5)': '110111'}:
            raise RuntimeError('equality words')
    seventeen = residue_clock_cycles.run(17, 6, 4)
    if [r['numerators'] for r in seventeen['cycles']] != [
            [65, 89, 125, 179, 260, 130],
            [73, 101, 143, 206, 103, 146], [85, 119, 170]]:
        raise RuntimeError('nonintegral denominator-seventeen control')
    a, b = Fraction(473, 19), Fraction(-5)
    for d, word in ((2, '110'), (5, '011111')):
        c = 2 ** (d - 2) - 3 ** (d - 2)
        actual = 2 ** (d + 1) * (a * Fraction(c, 2 ** (d + 1)) + b) - 3 ** d * b
        if actual != carry(tuple(map(int, word))):
            raise RuntimeError('zero-residue contracting control')
    if (473 + 8 * (-95) + 8 * 19) % 27 or not a < 32:
        raise RuntimeError('zero-residue original-prefix payment')
    return True


def adaptive_positive_fixture(q, row):
    """One ordinary integer in every tested finite prefix/residue class."""
    r, s = row['previous'], row['residue']
    future = row['killing_word'] if row['killing_word'] is not None else (2, 5)
    depths = (r,) + tuple(future) + (2,)
    word = tuple(bit for d in depths for bit in (1,) * d + (0,))
    rr, modulus = residue(word), 2 ** len(word)
    wanted = ((2 ** (r + 3) * s - 2 ** r) * pow(3 ** (r - 2), -1, q) - 1) % q
    parameter = (wanted - rr) * pow(modulus, -1, q) % q
    n = rr + modulus * (parameter + 64 * q)
    x, first = n, None
    for k, bit in enumerate(word):
        if x % 2 != bit:
            raise RuntimeError('ordinary arithmetic-profile fixture')
        x = T(x)
        if k == r:
            first = x
    if first is None or (first + 5) % 36 or ((first + 5) // 36) % q != s:
        raise RuntimeError('actual normalized source residue')
    return n


def adaptive_checks():
    """Chosen finite libraries: causal and future-dependent coverage differ."""
    causal = {q: adaptive_affine_game.run(q=q) for q in (17, 19)}
    if (any(not r['completed'] for r in causal.values())
            or [causal[q]['states'] for q in (17, 19)] != [333056, 418304]
            or [causal[q]['live'] for q in (17, 19)] != [6, 17]
            or causal[17]['coverage'] != {'2': [], '5': []}
            or causal[19]['coverage'] != {'2': [0], '5': [0]}):
        raise RuntimeError('finite adaptive causal coverage')
    offline = {q: adaptive_affine_game.offline(q=q, limit=1024) for q in (17, 19)}
    fixtures = []
    for q, report in offline.items():
        if len(report['rows']) != 2 * q:
            raise RuntimeError('every initial depth/residue class')
        for row in report['rows']:
            expected = 'universal' if q == 19 and row['residue'] == 0 else 'killed'
            if row['status'] != expected:
                raise RuntimeError('complete finite future-dependent coverage')
            if expected == 'killed' and len(row['killing_word']) > 6:
                raise RuntimeError('retained finite killing-word bound')
            fixtures.append(adaptive_positive_fixture(q, row))
    example = next(row for row in offline[17]['rows']
                   if row['previous'] == 5 and row['residue'] == 0)
    if (example['killing_word'] != (5, 2, 5, 5)
            or example['survivor_counts'] != [399, 100, 64, 12, 0]):
        raise RuntimeError('explicit source-residue killing word')
    restricted = {q: restricted_affine_game.run(q, 1) for q in (17, 19)}
    if ([restricted[q]['live'] for q in (17, 19)] != [12, 34]
            or restricted[17]['coverage'] != {'2': [], '5': []}
            or restricted[19]['coverage'] != {'2': [0], '5': [0]}):
        raise RuntimeError('first restricted-profile repair')
    return len(fixtures)


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    try:
        literal = literal_checks.main()
        checks.check('literal phase histories and arithmetic prefix controls',
                     [r['blocks'] for r in literal['unpaired']] == [4592, 2296]
                     and all(r['histories'] == 64 for r in literal['initial_repairs']))
        pair = paired_repair.main()
        checks.check('rational second descent and exact failed F-squared fixture',
                     pair['checked_blocks'] == 3160
                     and pair['exact_seed_repair']['blocks'] == 36)
        checks.check('all eight prefix rows, symbolic identities and whole cylinders', prefix_identities() == 8)
        trees = [dyadic_prefix.run_tail(*row) for row in dyadic_prefix.TAILS]
        checks.check('complete dyadic backward trees, not a word-length cutoff',
                     [len(r['tree']) for r in trees] == [5, 6, 5, 7]
                     and [r['absolute_depth_bound'] for r in trees] == [3, 3, 4, 5])
        counter = arithmetic_prefix.counterexample()
        checks.check('every smaller positive source avoids the exact entry target',
                     counter == dict(n=3487, tail_target=7033, input_depths=[5, 2, 2],
                                     smaller_ancestor_hits=[], starts_checked=3486,
                                     new_states=5506, max_trace=81)
                     and T(1) == 2 and T(2) == 1)
        arithmetic = [arithmetic_prefix.run(*args) for args in
                      ((5, 2, 2), (5, 2, 4), (5, 2, 6), (6, 2, 4), (6, 3, 4), (8, 2, 4))]
        checks.check('finite odd-residue coverage at the stated extra-odd depths',
                     [len(r['covered']) for r in arithmetic] == [0, 0, 1, 0, 1, 0]
                     and [r['parameter_modulus'] for r in arithmetic] == [9, 81, 729, 81, 81, 81])
        profiles = profile_context.main()
        checks.check('entire two-return-cylinder common-slope affine models',
                     [sorted(r['lam'] for r in row['records']) for row in profiles]
                     == [['13/16', '17/32'], ['23/32'], [], [], [], []])
        checks.check('finite bases of the arbitrary-future-context affine classification',
                     future_context_checks())
        clock = variable_clock.run()
        mixed_clock = mixed_variable_clock.main()
        checks.check('current-depth slopes and variable clocks on full two-return cylinders',
                     [r['slopes'] for r in clock['records']]
                     == [['17/32', '17/32'], ['17/32', '51/64'], ['13/16', '13/16']]
                     and clock['state_candidates'] == {'2': 93, '3': 23}
                     and mixed_clock == {'depth4_candidates': 11, 'records': []})
        checks.check('complete residue-clock cycle reduction and arbitrary-clock graph',
                     residue_clock_checks())
        checks.check('single-payment adaptive libraries and 72 ordinary profile fixtures',
                     adaptive_checks() == 72)
        checks.check('two refined ternary pullbacks, controls and eight fixed-source replays',
                     source_repairs.run() == 8)
        checks.check('ternary refinement and persistence at two later targets',
                     source_refinement.run() == 4)
        checks.check('complete 399-rule shadow crossing on one ordinary cylinder',
                     shadow_transport.palette_crossing() == 399)
        checks.check('same-source denominator repair and one-point coefficient reset',
                     shadow_transport.fixed_repair())
        checks.check('unweighted reset mass fails to control normalized leading drift',
                     shadow_transport.reset_mass())
        checks.check('shifted strip identities including positive offsets and both controls',
                     shadow_transport.strip_identities() == (3720, 1550))
        moving = moving_target.main()
        expected = {5: [1, 3, 7, 15, 31, 62, 124, 249],
                    6: [0, 1, 3, 6, 13, 28, 57, 115], 8: [0] * 8}
        checks.check('specified moving-target coverage and complete failure prefixes',
                     len(moving) == 24 and all(
                         r['covered'] == expected[r['D']][r['tail_returns']]
                         and r['total'] == 2 ** (r['tail_returns'] + 1)
                         and len(r['failures']) + r['covered'] == r['total'] for r in moving))
        zero = zero_offsets.main()
        checks.check('zero-carry offset table and finite error-interval killing',
                     [r['E_next'] for r in zero['possible_cycle_states']] == [None, 1, 1, 7, None, 10]
                     and [r['zero_blocks_to_kill'] for r in zero['moving_family']] == [3, 3, 3, 3, 4, 4, 5])
        positive = positive_limit.main()
        checks.check('one fixed-source positive-limit calibration and finite search',
                     positive['input_blocks'] == 45
                     and [r['maximum'] for r in positive['scans']] == [44, 5, 5, 6, 5]
                     and [r['offset'] for r in positive['calibration'] if r['D'] >= 43]
                     == [664885, 67501, 577])
        checks.check('carry counterexample, extrema and coefficient approximation', finite_algebra())
        coverage_checks.run(checks)
        payment_checks.run(checks)
        # Avoid presenting the counts as evidence for an infinite supplier.
        print('Finite computations completed; original-source coverage for arbitrary H2 remains open.')
    except (ArithmeticError, KeyError, OSError, RuntimeError, TypeError, ValueError) as error:
        checks.check('all exact obligations completed', False, repr(error))
    return checks.finish()


if __name__ == '__main__':
    sys.exit(main())
