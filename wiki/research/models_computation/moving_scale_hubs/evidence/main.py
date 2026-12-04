"""Recompute the moving-scale finite witnesses and exploratory tests.

Run from the repository root with:
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py

Full mode checks all domains documented in the evidence index. --quick reduces
the large dyadic graph range and the residue fitting grid, while retaining every
named counterexample. All decisive comparisons use exact integers or Fraction;
floating displays in helper return values are diagnostics only. No asymptotic
bound, source theorem, or independent verification tier is certified here.

--transport-only runs the complete-climber and arithmetic-cell portion alone;
its full finite domain is listed in the evidence index.
--maximal-only runs complete scalar banks, native peak recurrences, spatial
resolvents and their exact controls; --quick does not reduce this portion.

--density-only runs the complete modest predecessor forests, size/depth
comparison, summable mass and signed exit certificates. --quick does not
reduce these fixed domains.

--residual-only runs complete weighted residuals, corrected consumers and
exact signed profiles. --residual-extended adds the larger exploratory spine,
septenary and iid-law panels; their finite scopes are in the evidence index.

--packet-only replays complete signed transport, common-exit cone witnesses,
variable-length source coalescence, and the exact terminal root packets.
Its fixed domain is unchanged by --quick.

--history-only checks clocked source rewrites, actual-path forests, full-source
unit packets, disjoint ternary triples and complete first-dip witnesses.
Its fixed finite domain is unchanged by --quick.

--scale-only checks complete first-exit partitions through cutoff 4096, exact
two-scale birth/return identities, finite rational quadratic candidates,
packet Schur operators at 1024 and 4096, and exact divergence certificates.
This portion is included in full and quick mode with the same finite domain.

--pairs-only checks complete discounted and finite-height quadratic potentials,
heavy-component reductions, exact scalar interval fits and their countertests.
It uses only original sources below 4096; allow a few seconds. This fixed domain
is also included in full and quick mode. It proves no uniform upper estimate.

--residue-only checks exact shell/residue identities, finite Poisson equations,
logarithmic-precision norm tests and complete root first-dip witnesses at A=512.
It uses exact SymPy rational matrices and the original n<4096 paths. Allow one
minute. Uniform suppliers are not verified.

--credit-only checks complete first-coalescence banks, integer insertions and
certified 5/3 prices on the same original sources below 4096. Complete tails
are enclosed for every map. No uniform return or discrepancy bound follows.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from util import (
    annulus,
    bootstrap,
    branch_repair,
    branches,
    clocked_depth,
    clocked_emissions,
    clocked_energy,
    clocked_floor,
    clocked_moments,
    clocked_population,
    clocked_slow,
    deep_checks,
    density_checks,
    energy,
    exit_divergence,
    exit_partitions,
    exit_returns,
    fractional_checks,
    graph,
    history_checks,
    maximal_checks,
    packet_checks,
    packet_schur,
    pair_checks,
    pairs,
    phase,
    primitive,
    repairs,
    residual_checks,
    residue_checks,
    root_cap,
    selected,
    transport_checks,
)

from tools import Checker, evidence_parser


def eventual_census(checker, q, c):
    """Small E(a) test with repeats resolved and explicit unresolved starts."""
    cutoff, horizon, max_bits = 256, 10000, 512
    lower = Counter()
    early = Counter()
    high = Counter()
    post = Counter()
    unresolved = []
    for start in range(1, cutoff + 1):
        n, t, before_min, seen = start, 0, None, set()
        while n not in seen and t <= horizon and n.bit_length() <= max_bits:
            if start <= n <= cutoff:
                lower[n] += 1
                if 2**t <= n:
                    early[n] += 1
                if before_min is not None and before_min**2 < n:
                    post[n] += 1
                else:
                    high[n] += 1
            seen.add(n)
            before_min = n if before_min is None else min(n, before_min)
            n = graph.step(n, q, c)
            t += 1
        if n not in seen:
            unresolved.append(start)
    checker.check(f'eventual-hit partition for {q}x{c:+}', high + post == lower)
    checker.check(
        f'horizon subset for {q}x{c:+}', all(early[a] <= lower[a] for a in lower)
    )
    if q == 3:
        checker.check(f'complete stopping through 256 for {q}x{c:+}', not unresolved)
    # For any target a, lower[a]+#{unresolved starts <=a} is a valid upper bound;
    # some unresolved starts may already be counted, which only weakens it.
    print(
        json.dumps(
            {
                'eventual_map': [q, c],
                'cutoff': cutoff,
                'unresolved_starts': unresolved,
                'count_scope': 'exact'
                if not unresolved
                else 'lower bounds with explicit unresolved starts',
                'max_observed_E': max(lower.values(), default=0),
                'max_truncated_E': max(early.values(), default=0),
            }
        ),
        flush=True,
    )


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--residue-only',
        action='store_true',
        help='Check the actual-source residue and root first-dip evidence.',
    )
    parser.add_argument(
        '--credit-only',
        action='store_true',
        help='Check complete component credit and fractional-price certificates.',
    )
    parser.add_argument(
        '--pairs-only',
        action='store_true',
        help='Check complete pair potentials, finite-height reductions and exact counterexamples.',
    )
    parser.add_argument(
        '--scale-only',
        action='store_true',
        help='Check complete scale transport, exact birth/return laws and rational potential obstructions.',
    )
    parser.add_argument(
        '--history-only',
        action='store_true',
        help='Check complete path transport, original-source matching and first-dip witnesses.',
    )
    parser.add_argument(
        '--packet-only',
        action='store_true',
        help='Check signed reserves, variable coalescence and whole root packets only.',
    )
    parser.add_argument(
        '--residual-only',
        action='store_true',
        help='Check complete weighted residuals, profile formulas and finite witnesses only.',
    )
    parser.add_argument(
        '--residual-extended',
        action='store_true',
        help='Add the larger finite residual and random-law exploratory panels.',
    )
    parser.add_argument(
        '--density-only',
        action='store_true',
        help='Check complete density comparisons and signed exit certificates only.',
    )
    parser.add_argument(
        '--maximal-only',
        action='store_true',
        help='Check complete scalar credit, native peaks and spatial resolvents only.',
    )
    parser.add_argument(
        '--transport-only',
        action='store_true',
        help='Check the complete-climber and arithmetic-cell evidence only.',
    )
    parser.add_argument(
        '--clocked-only',
        action='store_true',
        help='Check exact fast floors and clocked population witnesses.',
    )
    args = parser.parse_args()
    checker = Checker()
    if args.residue_only:
        residue_checks.check(checker)
        return checker.finish()
    if args.credit_only:
        fractional_checks.check(checker)
        return checker.finish()
    if args.pairs_only:
        pair_checks.check(checker)
        return checker.finish()
    if args.scale_only:
        for module in (exit_partitions, exit_returns, packet_schur, exit_divergence):
            module.check(checker)
        return checker.finish()
    if args.clocked_only:
        for module in (
            clocked_floor,
            clocked_depth,
            clocked_energy,
            clocked_slow,
            clocked_moments,
            clocked_emissions,
            clocked_population,
        ):
            module.run_checks()
            checker.check(module.__name__ + ' exact checks completed', True)
        return checker.finish()
    if args.history_only:
        history_checks.check(checker)
        return checker.finish()
    if args.packet_only:
        packet_checks.check(checker)
        return checker.finish()
    if args.residual_only:
        residual_checks.check(checker, args.quick, args.residual_extended)
        return checker.finish()
    if args.density_only:
        density_checks.check(checker, args.quick)
        return checker.finish()
    if args.maximal_only:
        maximal_checks.check(checker, args.quick)
        return checker.finish()
    if args.transport_only:
        transport_checks.check(checker, args.quick)
        return checker.finish()
    residue_checks.check(checker)
    fractional_checks.check(checker)
    pair_checks.check(checker)
    for module in (exit_partitions, exit_returns, packet_schur, exit_divergence):
        module.check(checker)
    clocked_floor.run_checks()
    checker.check('clocked boxed floor exact certificate', True)
    packet_checks.check(checker)
    history_checks.check(checker)
    residual_checks.check(checker, args.quick, args.residual_extended)
    witness = json.loads((Path(__file__).parent / 'assets/witnesses.json').read_text())
    graph.check_small_graphs()
    bootstrap.tests()
    checker.check(
        'finite graph labels and first-repeat times agree with direct walks', True
    )
    checker.check(
        'bootstrap constants and analytic short-horizon witness',
        bool(bootstrap.constants()),
    )
    sterile = repairs.sterile_last_low()
    checker.check(
        'sterile nonperiodic witness',
        sterile['k'] == witness['sterile_last_low_k']
        and sterile['P_m(a)'] == 94
        and sterile['a_to_1_steps'] == 1143,
    )
    checker.check(
        'cycle and unrestricted-predecessor counterexamples',
        bool(repairs.actual_paths()),
    )
    power = energy.uniform_power_failure()
    checker.check(
        'minimum-power coefficient input',
        power['A'] == witness['minimum_power']['A']
        and [power['initial_coefficients'][j] for j in range(4, 8)]
        == witness['minimum_power']['initial_coefficients']
        and [power['transported_coefficients'][j] for j in range(4, 8)]
        == witness['minimum_power']['transported_coefficients'],
    )

    p = witness['pairing']
    labels, _ = graph.boundary_graph(1, p['A'], 3, 1)
    members = [n for n in range(1, p['A'], 2) if labels[n] == p['target']]
    leaves = [
        m
        for m in range(1, p['A'])
        if 4 * m >= 3 * p['A'] + 1 and m % 3 == 1 and labels[m] == p['target']
    ]
    checker.check(
        'complete half-pairing saturation witness',
        members == p['odd_members']
        and leaves == p['leaves']
        and 3 * len(leaves) > len(members),
    )
    o = witness['operator']
    low, _ = graph.boundary_graph(1, o['A'], 3, 1)
    high, _ = graph.boundary_graph(1, 2 * o['A'], 3, 1)
    checker.check(
        'arbitrary-input weight-jump witness',
        high[o['old_label']] == o['upper_label']
        and [n for n in range(1, o['A']) if low[n] == o['old_label']] == [o['minimum']]
        and min(n for n in range(1, 2 * o['A']) if high[n] == o['upper_label'])
        == o['minimum']
        and o['old_label'] % 27 == 14
        and o['upper_label'] % 27 == 8,
    )
    checker.check(
        'conditional consumer exponent comparisons',
        9**4 < 2 * 8**4 and 243**4 > 32 * 100**4 and 243**32 < 2**41 * 100**32,
    )
    checker.check('fixed phase vector', witness['phase_weights'] == primitive.PHASE)
    checker.check(
        'bounded inverse construction into selected leaves',
        selected.construction_checks() == 20084,
    )
    for A in range(4, 129):
        selected.two_band_check(A)
    checker.check('selected two-band identity at integer heights 4 through 128', True)
    annulus.small_witnesses()
    checker.check('complete annular first-dip and operator witnesses', True)
    checker.check(
        'root-transfer integer comparisons and exact minimum-event control',
        root_cap.root_checks()['integer_comparisons'],
    )
    floor = root_cap.perturb_floor()
    checker.check(
        'all 54 perturbed boxed-floor rows and their exact weight soundness',
        floor['rows'] == 54 and floor['theta_prime'] == '20993/32768',
    )
    checker.check(
        'inhabited wider-strip branch and least-root bypass witnesses',
        root_cap.repair_witnesses()['unit_entrances'] == [41, 55],
    )
    checker.check(
        'two incoming arms have one nested common-root congruence',
        branches.shared_modulus()['checked_family_members'] == 50,
    )
    for t in [128, 160, 200, 240, 300, 400]:
        peak = 3**t - 1
        A = 1 << ((peak // 4).bit_length() - 1)
        w = 3 * (1 << (t - 1)) - 1
        branches.branch_check(w, A, t)
    for k in [80, 96, 128, 160]:
        branches.branch_check(1, 1 << k)
    checker.check('three disjoint cones with exact upper-exit and cycle masks', True)
    checker.check(
        'Mersenne supported entrances on explicit large integer paths',
        annulus.mersenne_checks() == (48, 20),
    )
    for A in range(4, 129, 4):
        for q, c in [(3, 1), (3, -1), (5, 1)]:
            annulus.check(A, q, c)
    checker.check('annular chain bound at every multiple of four through 128', True)

    for A in range(4, 100):
        primitive.analyse(A, 3, 1)
    checker.check('primitive identities at every integer height 4 through 99', True)
    last_k = 11 if args.quick else 17
    expected_pairs = {
        # J, numerator(Z), denominator(Z), ancestry, branches, long-arm pairs.
        128: (9, 5, 8, 1, 2, 0),
        512: (102, 815, 64, 35, 10, 30),
        2048: (2220, 88617, 256, 313, 769, 875),
        32768: (2450, 165259, 16384, 471, 583, 484),
        131072: (7360, 677867, 65536, 1555, 1488, 1090),
    }
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        eventual_census(checker, q, c)
        for k in range(6, last_k + 1):
            A = 2**k
            graph.analyse(A, q, c)
            repairs.coalescence(A, q, c)
            repairs.two_scale(A, q, c)
            energy.minimum_transfer(A, q, c)
            row = primitive.analyse(A, q, c)
            annular_row = annulus.check(A, q, c)
            for selected_sources in [True, False]:
                cap = root_cap.cap_test(A, q, c, selected_sources)
                pair = pairs.analyse(A, q, c, selected_sources)
                if cap['Wlow'] != pair['J']:
                    raise ValueError('cap and complete path-pair counts disagree')
                if (q, c, selected_sources) == (3, 1, True):
                    if A in expected_pairs:
                        checker.check(
                            f'retained complete pair-distance witness at A={A}',
                            tuple(
                                pair[key]
                                for key in (
                                    'J',
                                    'Z_numerator',
                                    'Z_denominator',
                                    'ancestor',
                                    'branch',
                                    'beyond_root_modulus',
                                )
                            )
                            == expected_pairs[A],
                        )
                    checker.check(
                        f'finite masked distance and shell power probes at A={A}',
                        pair['Z_power_163_over_128']
                        and pair['shell_81_over_64']
                        and pair['Z_le_A'],
                    )
                    if A in [512, 2048]:
                        checker.check(
                            f'constant-one distance power 3/8 fails at A={A}',
                            not pair['Z_power_three_eighths'],
                        )
                    if A == 2048:
                        checker.check(
                            'actual unit-pair count exceeds A and retains long arms',
                            pair['J'] == 2220
                            and pair['support'] == 56
                            and pair['ancestor'] == 313
                            and pair['branch'] == 769
                            and pair['beyond_root_modulus'] == 875
                            and pair['both_beyond_root_modulus'] == 153
                            and pair['Z_numerator'] == 88617
                            and pair['Z_denominator'] == 256,
                        )
            if (q, c) == (3, 1):
                if annular_row['U'] != selected.two_band_check(A):
                    raise ValueError('annular and selected-source energies disagree')
                checker.check(
                    f'finite actual weighted entrance tail at A={A}',
                    annular_row['tail_within_annular_budget'],
                )
                checker.check(
                    f'finite actual odd-cohort transport at A={A}',
                    row['passes_97_40_exact'],
                )
            if (q, c) == (5, 1):
                checker.check(
                    f'5x+1 direct odd source at A={A}', row['max_new_odd_source'] == 1
                )
        for k in (6, 9) if args.quick else (6, 9, 12, 15, 18):
            bootstrap.census(2**k, q, c)
        checker.check(
            f'dyadic exact decompositions and horizon probes for {q}x{c:+}', True
        )
        checker.check(
            f'complete cap, pair, cut and local-merger identities for {q}x{c:+}',
            True,
        )

    branch_repair.check(checker)
    deep_checks.check(checker)
    transport_checks.check(checker, args.quick)

    maximal_checks.check(checker, args.quick)
    density_checks.check(checker, args.quick)

    training = set(range(32, 512)) | {2**k for k in range(9, 18)}
    heldout = (
        set(range(512, 2049))
        | {j * 2**k // 16 for k in range(11, 18) for j in range(16, 32)}
    ) - training
    checker.check(
        'declared fitting and held-out domains',
        len(training) == 489 and len(heldout) == 1639,
    )
    grid = (training | heldout) if not args.quick else set(range(32, 100)) | {512, 2048}
    mod9_failures = []
    for A in sorted(grid):
        r = phase.row(A)['coefficients']
        value = sum(sum(r[j::9]) * v for j, v in enumerate(witness['phase_weights']))
        if value > 0:
            raise ValueError(f'fixed mod-27 full-integer fit fails at {A}')
        if (
            A in heldout
            and sum(
                sum(r[j::3]) * v for j, v in enumerate(witness['initial_mod9_weights'])
            )
            > 0
        ):
            mod9_failures.append(A)
    checker.check('fixed mod-27 finite full-integer fit', True)
    if not args.quick:
        checker.check(
            'mod-9 fitting does not generalize to its held-out grid',
            len(mod9_failures) == 11,
        )
    print(
        f'Finite scope: {len(grid)} phase heights; dyadic primitive heights 2^6 through 2^{last_k}.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
