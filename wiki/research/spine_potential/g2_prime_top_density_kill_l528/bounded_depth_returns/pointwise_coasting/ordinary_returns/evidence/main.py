"""Exact ordinary returns, late paid merger and finite GE completions.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/main.py

Default is the complete check, normally under 60 seconds and 1 GiB. Mathematical
decisions use Python integers, Fraction and the repository Checker; logarithms
are reported only as diagnostics. Exact inputs are the
JSON assets beside this entry point and explicit finite words in the helpers.
The 713/712-letter certificate is
checked against both literal histories and its independent affine-word maps.
The fixed 6903-bit source and its paid half-prefix are followed to repetition;
full ternary D values use L9336's explicit cutoff. All 109 and 108 paid prefixes
of the two smaller fixtures are followed to repetition, with failed caps fatal.
Native signed-three and five maps retain their own literal words and carries.
Five-map scans are explicitly capped and do not certify complete futures.

Checks also cover the moving odd-count scheduler, first-height scheduler,
primitive collision forms at the three specified original-source coordinates,
and binary lifting of finite GE words. No finite check proves infinite GE
exclusion, a cofinal supplier, the monomial asymptotic theorem, or L528.
Those mathematical statements and the finite-to-infinite reductions have their
own prose proofs. Output JSON is disposable and never a cached certificate.

The growing-return checks replay the complete 3094-bit and 28015-bit sources
and their fixed half-prefixes, streaming the larger futures. They distinguish
maximum future depth from D(z)=sup_r(3*v2(T^r(z)+1)-2*r). The rational anchor
certificate checks 213 phases and two period multipliers; L9346 supplies the
reduction from those finite inequalities to every repeated-M1 segment. Shadow
tests use four fixed finite words, exact real-tail intervals and modular lifts;
they do not construct any ordinary infinite word. The finite graph and switched
anchor tests explicitly retain their caps and make no all-depth claim.

The minimum and polynomial checks add a long cheaper ancestor, one fixed
69-block ordinary complexity witness, and complete quadratic/cubic source
pairs. They check critical-point transport, both native controls, the two-arc
arithmetic and all declared auxiliary-form coordinates. Their infinite
statements have separate prose proofs; no actual merger occurrence theorem
is inferred from polynomial transport alone.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import (
    complexity_checks,
    growing_mergers,
    height_returns,
    late_pair,
    minimum_checks,
    odd_returns,
    polynomial_pairs,
    shadow_checks,
)
from util.arithmetic import ASSETS, CHECKS, FIXED, branch


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=Path(__file__).parent / 'output')
    args = parser.parse_args()
    check = Checker()
    check.check(
        'fixed large-source parameters',
        (FIXED['odd_prehistory'], FIXED['odd_part']) == (6894, 61),
    )
    words = json.loads((ASSETS / 'merger_words.json').read_text())
    check.check(
        'certificate alphabet and lengths',
        all(set(w) <= {'0', '1'} for w in words.values())
        and len(words['input']) == 713
        and len(words['output']) == 712,
    )
    pi, ci, mi, ri = branch(words['input'])
    po, co, mo, ro = branch(words['output'])
    check.check(
        'frozen certificate gives a common future on one joint cylinder',
        pi == po == 3**360
        and mi == 2 * mo
        and ci + pi == 2 * co
        and ri == 2 * ro + 1
        and (ri + 1) // 8 == 61 * pow(3, 6894, 2**710) % 2**710,
    )

    odd = odd_returns.first_tests()
    check.check(
        'literal positive-three GE domains',
        [r[3] for r in odd['maps']['3,1']['GE']] == [91, 39],
    )
    check.check(
        'literal new positive-three blocks',
        [r[1] for r in odd['maps']['3,1']['A']] == [5, 7]
        and [r[1] for r in odd['maps']['3,1']['B']] == [2363, 2491],
    )
    check.check(
        'native-five deposits are not relabeled ternary deposits',
        [r[1] for r in odd['maps']['5,1']['A']] == [7, 9]
        and [r[1] for r in odd['maps']['5,1']['B']] == [26623, 26751],
    )
    check.check(
        'actual mergers missed by the origin or equal-clock gate',
        [(r['t'], r['s'], r['value'], r['odd_counts']) for r in odd['point_mergers']]
        == [(12, 11, 2, [6, 5]), (250, 104, 20, [149, 60])],
    )
    check.check(
        'native-cycle drift controls',
        [
            (odd['drift_controls'][key]['ox'], odd['drift_controls'][key]['oy'])
            for key in ('3,-1', '5,1')
        ]
        == [(401, 599), (258, 239)],
    )
    entry = odd['schedulers']['GE_entry_min']
    check.check(
        'complete future defeats the record-growth repair',
        entry['last_peak_test']
        == {
            's': 160,
            'value': 1254145411356067040595812,
            'complete_later_max': 627072705678033520297906,
            'cycle_start': 523,
            'first_repeat': 525,
        },
    )
    cuts = [r for r in entry['rows'] if r['t'] >= 110]
    check.check(
        'moving odd-count return cuts and full depths',
        [(r['t'], r['s'], r['full_D_input'], r['full_D_output']) for r in cuts]
        == [(116, 160, 9, 0), (123, 177, 9, 4), (130, 185, 0, 1)],
    )

    height = height_returns.run()
    check.check(
        'complete paid banks, not truncated output horizons',
        [height['banks'][k]['bank_size'] for k in ('entry', 'leaf')] == [109, 108]
        and [
            height['banks'][k]['earliest_paid_merger']['first_common_input'][0]
            for k in ('entry', 'leaf')
        ]
        == [556, 563],
    )
    check.check(
        'first-height growth does not bound full output D',
        [r['D_output'] for r in height['height_returns']['A']['rows']]
        == [23, 25, 27, 29, 31]
        and [r['D_input'] for r in height['height_returns']['A']['rows']]
        == [6, 5, 5, 6, 6],
    )
    check.check(
        'height forms are nonzero at all three outside-cylinder fixtures',
        len(height['frozen_height_gates']) == 9
        and all(
            not e['vanishes'] and not e['in_domain']
            for f in height['frozen_height_gates']
            for e in f['evaluations'].values()
        ),
    )

    late = late_pair.run()
    hit = late['complete_pair']['first_common_input']
    check.check(
        'retained certificate matches the unchanged ordinary histories',
        hit['input_suffix_after_h'] == words['input']
        and hit['output_suffix_after_h'] == words['output'],
    )
    check.check(
        'post-bit return has a growing defect with full D at most nine',
        [
            (
                late[k]['t'],
                late[k]['s'],
                late[k]['D_input']['D'],
                late[k]['D_output']['D'],
            )
            for k in ('near', 'next')
        ]
        == [(6904, 6903, 9, 6), (6911, 6905, 9, 1)]
        and late['near']['gap'] == 4
        and late['next']['gap'] > 4,
    )
    check.check(
        'first paid merger and full-future endpoint depth',
        (hit['t'], hit['s'], hit['odd_input'], hit['odd_output'], hit['full_D']['D'])
        == (7607, 7606, 7254, 7254, 6)
        and hit['value'].bit_length() == 10794,
    )
    check.check(
        'complete pair termination, price loss and language exit',
        late['complete_pair']['input_first_one'] == 58538
        and late['complete_pair']['output_first_repeat'] == 58538
        and late['complete_pair']['output_cycle_start'] == 58536
        and late['complete_pair']['first_price_loss'] == 58493
        and late['GE_block_count'] == 3,
    )
    check.check(
        'late forms evaluated in the original coordinate',
        [all(e['vanishes'] for e in f['evaluations'].values()) for f in late['forms']]
        == [False, False, True]
        and all(
            not e['in_domain'] for f in late['forms'] for e in f['evaluations'].values()
        ),
    )
    check.check(
        'finite-word lifting base cases',
        [r['h'] for r in late['finite_word_construction'][:4]]
        == [238, 6894, 6494958, 878910190],
    )
    growing = growing_mergers.run()
    expected = json.loads((ASSETS / 'growing_fixtures.json').read_text())
    fixed = growing['fixed']
    second = growing['second_bridge']
    check.check(
        'first growing return uses one original and its complete paid future',
        fixed['source'] == expected['five']['source']
        and fixed['prefix'] == expected['five']['prefix']
        and fixed['first_common_clocks'] == expected['five']['first_common_clocks']
        and fixed['entry_clocks'] == expected['five']['entry_clocks']
        and fixed['return_clocks'] == expected['five']['return_clocks']
        and [row['first_one'] for row in fixed['sources']]
        == expected['five']['first_one']
        and [row['first_price_loss'] for row in fixed['sources']]
        == expected['five']['first_price_loss'],
    )
    check.check(
        'price-one growing return and complete streamed futures',
        second['source'] == expected['one']['source']
        and second['prefix'] == expected['one']['prefix']
        and second['first_aligned_merger'] == expected['one']['first_aligned_merger']
        and second['entry_clocks'] == expected['one']['entry_clocks']
        and second['return_clocks'] == expected['one']['return_clocks']
        and [row['first_one'] for row in second['sources']]
        == expected['one']['first_one']
        and [row['first_price_loss']['clock'] for row in second['sources']]
        == expected['one']['first_price_loss'],
    )
    check.check(
        'full D envelopes are distinct from maximum future valuations',
        [row['full_future_D_at_merger'] for row in fixed['sources'] + second['sources']]
        == [6, 6, 6, 6]
        and [
            row['max_future_depth_at_merger']
            for row in fixed['sources'] + second['sources']
        ]
        == [14, 14, 17, 17],
    )
    check.check(
        'delayed gates cover four odd-unit classes and two larger odd parts',
        [
            [row['u'], row['h'], row['extra_odd_steps'], row['after_bit_boundary']]
            for row in growing['delayed_gate_lifts']
        ]
        == expected['delayed_lifts'],
    )
    check.check(
        'constant-block anchor has the specified contracting output cycle',
        growing['constant_block_barrier']['output_cycle_word']
        == expected['anchor_word']
        and growing['constant_block_barrier']['pair_period'] == 189,
    )
    check.check(
        'complete unmatched-clock tests are finite, positive and originally paid',
        [row['first_common_clocks'] for row in growing['unmatched_clock_first_test']]
        == [[427, 426], [24677, 23362]],
    )
    check.check(
        'new equality forms vanish and growth forms do not at the three outside-domain inputs',
        all(
            row['gate_form']
            == row['merger_form']
            == row['second_bridge_gate']
            == row['second_bridge_merger']
            == 0
            and row['height_sign'] == row['second_bridge_height_sign'] == 1
            and row['outside_every_delayed_gate_domain']
            for row in growing['auxiliary_forms']['evaluations']
        ),
    )
    shadows = shadow_checks.run()
    check.check(
        'all finite shadow words replay in their literal ordinary domains',
        {key: row['shadow_boxes'] for key, row in shadows['finite'].items()}
        == expected['shadow_boxes'],
    )
    minimum = minimum_checks.run()
    complexity = complexity_checks.run()
    polynomials = polynomial_pairs.run()
    additions = json.loads((ASSETS / 'minimum_polynomial_fixtures.json').read_text())
    check.check(
        'long ancestor retains its exact originals and prices',
        all(
            (
                list(minimum['long_ancestor'][key])
                if isinstance(minimum['long_ancestor'][key], tuple)
                else minimum['long_ancestor'][key]
            )
            == value
            for key, value in additions['long_ancestor'].items()
        ),
    )
    check.check(
        'initial output pump misses an actual later merger',
        minimum['fixed_prefix_pump']['initial_pump_hit'] is False
        and minimum['fixed_prefix_pump']['first_actual_merger'] == [250, 104, 20],
    )
    check.check(
        'one fixed ordinary post-bit word has the retained factor complexity',
        all(
            complexity[key] == value
            for key, value in additions['finite_complexity'].items()
        ),
    )
    quadratic = polynomials['two_block_fixed_pair']
    check.check(
        'fixed quadratic pair has two GE blocks and a complete bounded output',
        quadratic['k'] == additions['polynomial_pair']['k']
        and quadratic['n'] == 2**2053 - 1
        and quadratic['m'] == 2**1027 - 1
        and quadratic['entry'][:2] == [2056, 1028]
        and quadratic['ge_labels_from_entry'] == [0, 1]
        and list(quadratic['first_common_future']) == [17621, 9141, 20]
        and quadratic['first_one'] == [17627, 9147]
        and quadratic['max_output_complete'] < quadratic['entry'][2],
    )
    check.check(
        'unrestricted polynomial transport distinguishes a pre-hit from merger',
        [
            row['discriminant_is_rational_square']
            for row in polynomials['old_pair_transport']['transported_cuts']
        ]
        == [False, True]
        and quadratic['post_entry_merger_quadratic']['vertex_v2'] == -8114,
    )
    check.check(
        'new polynomial forms retain their distinct coordinates and fixture answers',
        all(
            not test['vanishes'] and not test['in_initial_word_domain']
            for row in polynomials['original_relation_forms']
            for test in row['evaluations']
        )
        and all(
            not test['vanishes'] and test['sign'] == 1
            for row in polynomials['scalar_collision_forms']
            + polynomials['cubic_repair']['scalar_collision_forms']
            for test in row['evaluations']
        )
        and all(
            row['fixture_residual_signs'] == [-1, -1, -1]
            for row in polynomials['formal_tests']['two_to_one_word_cases']
        ),
    )
    check.check(
        'all exact helper obligations, including native carry identities', CHECKS.passed
    )
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'ordinary_returns.json').write_text(
        json.dumps(
            {
                'odd_returns': odd,
                'height_returns': height,
                'late_pair': late,
                'growing_mergers': growing,
                'shadows': shadows,
                'minimum_price': minimum,
                'finite_complexity': complexity,
                'polynomial_pairs': polynomials,
            },
            indent=2,
            default=polynomial_pairs.default,
        )
        + '\n'
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
