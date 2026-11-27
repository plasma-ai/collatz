"""Exact finite evidence for pointwise coasting and completion clocks.

Run from the repository root with:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/main.py

Uses integers and Fraction for every mathematical decision; floating logarithms
are diagnostics only. Checks original binary carries, exact local balance on
three maps, paid finite sources, complete output-future palette failures,
completion clocks and controls, a 131083-letter sparse formal prefix,
finite full-depth certificates, fixed proper-prefix source banks, and
canonical versus noncanonical ordinary hits, paired return words and a
70,007-letter forced-bit prefix, exact two-word viability below 2**96,
two-pump exclusion boxes, and an eight-step merger cylinder with its controls.
Also checks local source surgery, paired identity cylinders, biased finite
source histories, the complete descent-reset box, and future-floor estimates. Further checks retain a pre-merger noncanonical
paid hit, 512 early-history lifts, 256 released-word lifts, a 1225-slope
palette on ten sources, shared original-bit carries, and six binary-block
least lifts. Every output future used for a no-hit result must repeat.
Finite sample selection uses the fixed pseudorandom seed 41; every retained
arithmetic obligation and cylinder mass uses integer or rational arithmetic.
The finite source lists and coefficient sets are explicit in util/. No external
data or private runtime files are read. Default is the full check, expected to
take under two minutes and under 1 GiB. Output JSON is disposable. No divergent
ordinary orbit, infinite supplier, H2 frequency theorem, or proof tier is
established by these finite computations.
"""

from fractions import Fraction as F
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.arithmetic import CHECKS
from util import completion_tests as completion
from util import local_tests as local
from util import palette_tests as palette
from util import ordinary_hits, restricted_palette, sparse_test
from util import block_viability, merger_cylinder, pumped_bridges, return_blocks
from util import ordinary_repairs, recurrence_tests


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=Path(__file__).parent / 'output')
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    check = Checker()
    results = {}
    for name in ('ordinary_carry', 'local_balance', 'crash_windows',
                 'formal_tape_cuts', 'restricted_supplier', 'clock_comparison'):
        results[name] = getattr(local, name)()
        check.check(name + ' exact obligations', CHECKS.passed)

    check.check('three literal carry grids',
                [r['steps'] for r in results['ordinary_carry']] == [5850] * 3)
    check.check('local balance coverage on the three maps',
                [r['exact_edges'] for r in results['local_balance']] == [4022, 4734, 2438])
    results['completion'] = {
        'B': completion.b_sources(), 'half': completion.half_family(),
        'controls': completion.controls(),
        'compact_denominators': completion.compact_denominators(),
        'complement': completion.source_complement(),
        'formal': completion.formal_tape_test(),
    }
    cc = results['completion']
    check.check('completion identities and controls', CHECKS.passed)
    check.check('B new slope counts',
                [r['queue']['distinct_slopes'] for r in cc['B']] == [31, 18, 100, 30, 42, 28])
    check.check('B negative same-clock carry failure times',
                [r['first_positive_synchronous_gap'] for r in cc['B']] == [42, 45, 50, 45, 47, 45])
    check.check('full envelopes at half-source bit boundaries',
                [r['boundary']['full_envelope'] for r in cc['half']] == [10, 0, 0, 1, 0, 4])
    check.check('large half-source post-boundary checkpoints',
                cc['half'][-1]['shallow_post_boundary'] == 37
                and cc['half'][-1]['first_smaller_input'] == 357)
    check.check('compact slope denominators at true source boundary',
                [r['slope_denominator_bits'] for r in cc['compact_denominators']] == [39, 115, 381, 1145])
    check.check('rational formal prefix-and-tail control',
                cc['formal']['exact_formal_queue_checks'] == 5937)

    results['palette'] = []
    expected = [[46, 47, 47], [49, 55, None], [54, 55, 55],
                [49, 62, 71], [51, 54, 63], [49, 54, None]]
    for lift, failure_cuts in zip((0, 1, 2, 5, 11, 37), expected):
        n = 17948509257119 + (1 << 45) * lift
        m = F(17 * 3**19 * (27 * n + 59), 2**38) - 2
        if m.denominator != 1:
            raise ValueError('nonintegral B source')
        tests = [palette.test(n, int(m), F(17, 32), 36, 0, F(-10, 27), I,
                              initial_a=F(17, 108)) for I in (4, 8, 16)]
        known = [palette.test(n, int(m), F(17, 32), 36, 3, F(-5, 4), I)
                 for I in (4, 8, 16)]
        check.check(f'complete finite-strip failure cuts for B lift {lift}',
                    [r['failure_input_cut'] for r in tests] == failure_cuts
                    and [r['failure_input_cut'] for r in known] == failure_cuts)
        check.check(f'B slope set sizes for lift {lift}',
                    [r['slopes'] for r in tests] == [44, 85, 167])
        results['palette'].append(dict(kind='B', lift=lift, tests=tests, known=known))
    for N in (5, 11, 21, 51, 101):
        n = 8**N - 5
        tests = [palette.test(n, (n - 1) // 2, F(1, 2), 0, 0, F(0), I)
                 for I in (4, 8, 16)]
        cuts = [6, 10, None if N == 5 else 19]
        check.check(f'complete finite-strip failure cuts for half N={N}',
                    [r['failure_input_cut'] for r in tests] == cuts)
        results['palette'].append(dict(kind='half', N=N, tests=tests))

    results['restricted_palette'] = restricted_palette.run()
    check.check('six original B phase maps', len(results['restricted_palette']['palette']) == 6)
    check.check('six-map failed edge starts',
                [r['failure_at'] for r in results['restricted_palette']['rows']] == [41, 41, 49, 41, 42, 41])
    check.check('no later six-map return before input order loss',
                all(r['total_return_hits'] == 0 for r in results['restricted_palette']['rows']))
    results['sparse'] = sparse_test.run()
    check.check('sparse formal prefix coverage', results['sparse']['length'] == 131083)
    check.check('sparse formal shallow counts',
                [r['shallow'] for r in results['sparse']['intervals']] == [62, 74, 84, 82])
    results['ordinary_hits'] = ordinary_hits.run()
    check.check('ordinary full-depth, source-bank, and carry controls', CHECKS.passed)
    results['return_blocks'] = {
        'exact': return_blocks.exact_witnesses(),
        'formal_tape': return_blocks.polynomial_tape(),
    }
    rb = results['return_blocks']
    check.check('twelve exact return rows and the fixed post-bit source',
                rb['exact']['palette_size_with_entrance'] == 12
                and rb['exact']['positive_finite']['n'] == 24243964936191
                and rb['exact']['positive_finite']['first_lower_order'] is None
                and [rb['exact']['positive_finite'][key] for key in ('Dx', 'Dy')] == [9, 4])
    check.check('literal return maps and formal run bounds',
                rb['exact']['return_maps'] == {
                    'A': ['3/4', '1/2'],
                    'B': ['4782969/4194304', '10007417/4194304']}
                and rb['exact']['max_odd_runs'] == {'input': 13, 'output': 10})
    check.check('forced-bit prefix coverage',
                rb['formal_tape']['checked_through'] == 70007
                and [r['clock'] for r in rb['formal_tape']['forced_source_bits']]
                == [16385, 32771, 65539])
    results['block_viability'] = block_viability.run()
    bv = results['block_viability']
    check.check('complete finite two-return coverage and sole survivor',
                [r['cylinder_nodes'] for r in bv['ternary_covers']] == [63, 967, 14287]
                and [r['leaves'] for r in bv['ternary_covers']] == [8, 95, 1384]
                and all([c['n'] for c in r['cycles']] == [2] for r in bv['ternary_covers'])
                and bv['ternary_covers'][-1]['longest']['time'] == 108)
    check.check('fixed-word divisibility controls',
                [r['v2_shadow'] for r in bv['repeat_checks']] == [23, 45, 94, 179])
    results['pumped_bridges'] = {
        'zero_certificate': pumped_bridges.zero_certificate(),
        'forward': [pumped_bridges.scan(3, 1, 1000),
                    pumped_bridges.scan(3, -1, 200),
                    pumped_bridges.scan(5, 1, 1000)],
        'reverse': pumped_bridges.reverse_scan(1000),
    }
    pb = results['pumped_bridges']
    check.check('both complete exclusion boxes',
                [r['checked'] for r in pb['zero_certificate']['boxes']] == [5544, 29601])
    check.check('bounded pump scans and cousin controls',
                all(not r['integer_hits'] for r in pb['forward'])
                and not pb['reverse']['integer_hits'])
    results['merger_cylinder'] = merger_cylinder.run()
    mc = results['merger_cylinder']
    check.check('full reset word, depth and actual merger',
                mc['reset_output_word'] == '00011011101111010011101101111110011110001010100'
                and mc['reset_output_D'] == [0, 1]
                and mc['meeting'] == {'input_time': 19, 'output_time': 64, 'value': 20})
    check.check('complete envelopes along the actual reentry',
                [r['Dy'] for r in mc['rows']] == [3, 5, 7, 9, 6, 3, 0, 0, 0])
    check.check('fixed-history lifts do not supply the merger row',
                [r['same_gate_row'] for r in mc['fixed_history_lifts']] == [True, False, False])
    results['ordinary_repairs'] = ordinary_repairs.run()
    check.check('source repairs, complete reset classification, and future-floor controls',
                CHECKS.passed)
    results['recurrence_tests'] = recurrence_tests.run()
    check.check('fixed-source recurrence witnesses, complete finite repairs, and binary blocks',
                CHECKS.passed)
    check.check('all optimization-safe arithmetic obligations', CHECKS.passed)
    (args.outdir / 'finite_results.json').write_text(json.dumps(results, indent=2))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
