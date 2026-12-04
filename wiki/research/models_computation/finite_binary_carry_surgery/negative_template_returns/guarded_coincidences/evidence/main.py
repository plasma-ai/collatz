"""Exact source-weight and guarded-coincidence evidence.

Run:
uv run --no-sync python
wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/main.py

Default and --quick perform the same full finite checks. Inputs are the 94
explicit source candidates in assets and the exact witnesses in these modules.
Checks include all capped native graphs, 3983 positive-weight constructions,
six determinant-prime repairs, nine local probes, and the
explicit changed-clock certificate, exact content bounds, same-ratio returns,
terminal boundary budgets and input-anchor uniqueness through 2**10000. Integer and Fraction arithmetic only;
dependencies: repository tools, Python standard library. Expected runtime
under two minutes, memory below 1 GiB. No cache or external input is consumed.
The probes establish only their named finite domains, not a universal source
selector or a proof of the unit-cycle target. All obligations survive -O.
"""

from __future__ import annotations

from fractions import Fraction as F

from util import (
    anchor_rigidity,
    audit,
    boundary_checks,
    coincidence,
    completion,
    content_cycles,
    credit,
    prime_repair,
    rigidity_bounds,
    source_selector,
    terminal_blocks,
    terminal_controls,
    unit_guards,
    weight_saturation,
    window_and_guards,
)
from util.common import CHECK, require

from tools import evidence_parser


def explicit_certificate() -> None:
    """Check every row, chart identity, switch and cyclic boundary."""
    q = 5
    xs = audit.cycle(q, 187)
    ys = audit.cycle(q, 19)
    require(
        (len(xs), sum(x % 2 for x in xs), max(xs)) == (27, 17, 4162),
        'source type and whole maximum',
    )
    require(ys == [19, 31, 49, 76, 38], 'literal output cycle')
    require(audit.word(xs) == '111111011101101001011110000', 'source word')
    require(max(ys) < min(xs), 'output lies below every source row')
    w = audit.word(xs)
    u = '11001' * 5 + '1100'
    require(audit.carry(w) == 189900931, 'source carry')
    require(audit.carry(u) == 1239440455, 'output tail carry')
    f0 = (F(1, 8), F(-7 * q, 8))
    f1 = (F(3, 16), F(-13 * q, 16))
    f2 = (F(1, 2), F(-25 * q, 2))
    require(
        (F(3, 2) * f0[0], F(3, 2) * f0[1] + F(q, 2)) == f1,
        'one output odd step is an affine identity',
    )
    require(f0[0] * xs[0] + f0[1] == 19, 'initial boundary')
    require(
        f1[0] * xs[0] + f1[1] == f2[0] * xs[0] + f2[1] == 31,
        'switch at the same actual source row',
    )
    ai, bi, xe = coincidence.affine(q, xs[0], 27)
    ao, bo, ye = coincidence.affine(q, 31, 29)
    require(xe == xs[0] and ye == 19, 'both final physical boundaries')
    require(
        (ao * f2[0], ao * f2[1] + bo) == (f0[0] * ai, f0[0] * bi + f0[1]),
        'complete affine return',
    )
    require(F(1, 2) / F(3, 16) == F(8, 3), 'switch jump')
    require(2 * 18 - 30 - (2 * 17 - 27) == -1, 'total excess cost')
    negative = set()
    for start in [-1, -5, -17]:
        negative.update(audit.cycle(1, start))
    require(negative == {-a for a in coincidence.PHASES}, 'native negative phases')
    for a, r, b, s, z, expected_credit in [
        (1, F(1, 24), 61, F(1, 18), 169, 0),
        (17, F(9, 256), 25, F(1, 27), 127, 2),
    ]:
        require(
            -a + r * (4079 + a) == -b + s * (4079 + b) == z,
            'literal unit 4079 coincidence',
        )
        c, e2, e3 = coincidence.slopes(s / r)
        require(c == 1 and -e2 - 2 * e3 == expected_credit, 'unit switch credit')


def main() -> int:
    """Run every declared finite check and report failed obligations."""
    evidence_parser(__doc__).parse_args()
    explicit_certificate()
    isolated = audit.run()
    require(
        (isolated['claimed_count'], isolated['certified_count']) == (94, 31),
        'exact candidate-list isolation coverage',
    )
    means = weight_saturation.run()
    require(means['interior_integers_checked'] == 3983, 'weight construction coverage')
    require(means['successful']['h'] == 16, 'retained large-weight calibration')
    windows = window_and_guards.run(isolated)
    require(len(windows['high_precision']) == 31, 'all certified window controls')
    repairs = prime_repair.run()
    require(
        [(r['equal_ratio'], len(r['two_phase'])) for r in repairs]
        == [(0, 0), (0, 0), (7, 6), (5, 1), (0, 0), (3, 1)],
        'complete six-case prime repair scope',
    )
    require(
        all(not w['native_q_output'] for r in repairs for w in r['two_phase']),
        'no denominator clearing accepted as original integrality',
    )
    completed = completion.run()
    require(len(completed['q1753_completions']) == 5, 'all contracting completions')
    require(
        all(
            set(r['trace']['cycle'] or []) == {1753, 3506}
            for r in completed['q1753_completions']
        ),
        'completion terminal collapse',
    )
    require(
        [(r['k'], r['h'], r['a'], r['b'], r['x'], r['y']) for r in completed['family']]
        == [(5, 8, 2, 3, 4079, 127)],
        'parametric guard domain through k=400',
    )
    graphs = coincidence.run()
    require(
        any(
            r['q'] == 5
            and min(r['output']) == 19
            and (r['mode'] == 'smooth')
            and r['witness']
            for r in graphs
        ),
        'complete changed-type graph witness',
    )
    require(
        all(r['witness'] is None for r in graphs if r['q'] != 5),
        'named non-five controls in both catalogue classes',
    )
    greedy = credit.run()
    require(
        all(r['witness'] is None for r in greedy),
        'greedy credit loses all certificates',
    )
    selected = source_selector.run()
    require(
        [(r['states'], r['seeds']) for r in selected]
        == [(4487, 1913), (4110, 2776), (3527, 1753), (735, 196)],
        'source-only seed coverage',
    )
    require(
        [len(r['certificates']) for r in selected] == [1, 0, 0, 0],
        'source-only certificate outcomes',
    )
    require(
        selected[0]['certificates'][0]['output'] == [19, 31, 49, 76, 38],
        'source-only returned output',
    )
    guards = unit_guards.run()
    require(
        (
            guards['bound'],
            guards['pairs'],
            guards['nonterminal_entry_pairs'],
            len(guards['large']),
        )
        == (50000, 5563, 5379, 2674),
        'finite unit guard coverage counts phase-pair occurrences',
    )
    boundary = boundary_checks.run()
    require(
        boundary['closed_coverage_counterexample']['no_mixed_chart_rows']
        == [1048, 524],
        'closed boundary coverage counterexample',
    )
    require(
        433 in boundary['equal_anchor_terminal_prefix']['holes'],
        'ordinary unit intermediate row has no permitted terminal chart',
    )
    require(
        [len(r['same_ratio_certificates']) for r in boundary['source_only_same_ratio']]
        == [7, 0, 0],
        'source-only same-ratio selector on the three stated sources',
    )
    rigidity = rigidity_bounds.run()
    require(
        rigidity['single_threshold_k'] == 2320141129648463227,
        'exact conditional smooth-switch threshold',
    )
    require(
        rigidity['cascade_thresholds']
        == {'100': 88527978, '1000': 40334565, '1000000': 1040328},
        'exact distinct-content thresholds',
    )
    content_cycles.run()
    terminal = terminal_blocks.run()
    require(
        terminal['last_excluded_k']['k'] == 590, 'terminal block-length consequence'
    )
    anchors = anchor_rigidity.run()
    require(
        anchors['anchor_uniqueness']['all_ambiguous_rows_at_most'] == 181439,
        'complete large-row terminal input-anchor test through 2**10000',
    )
    charge = anchors['terminal_excess_charge']
    require(
        charge['conditional_source_excess_min'] == 27172759629,
        'conditional ordinary unit source-excess floor',
    )
    require(
        charge['last_excluded']
        == {
            'k': 8933,
            'boundary_count_upper': 4528069020,
            'source_excess_upper': 27168414120,
        },
        'certified terminal boundary charge at 2**8933',
    )
    require(
        charge['first_not_excluded']['k'] == 8934,
        'next integer scale is not excluded by this charge',
    )
    terminal_controls_result = terminal_controls.run_all()
    require(
        [
            (
                r['source_excess'],
                len(r['all_mixed_chart_rows']),
                r['terminal_budget_upper'],
            )
            for r in terminal_controls_result
        ]
        == [
            (1, 5, 70),
            (1, 5, 63),
            (6, 24, 212),
            (2, 8, 86),
            (7, 25, 232),
            (7, 2, 12),
            (10, 22, 132),
            (4, 0, 0),
        ],
        'exact mixed-anchor boundary inventories and weighted budgets',
    )
    require(
        [bool(r['equal_anchor_terminal_walk']) for r in terminal_controls_result]
        == [True, True, True, False, False, False, False, False],
        'complete declared native terminal-output controls',
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
