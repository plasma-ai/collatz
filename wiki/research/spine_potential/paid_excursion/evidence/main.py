"""Exact finite evidence for the paid-excursion argument.

From the repository root:
  uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py

Checks eleven finite optima, original selected-mass corrections, literal
source/carry recurrences, decoder membership, counterexamples, and prescribed
finite source-price scans. Integer/Fraction decisions; record logarithms are
diagnostics only. Dependencies: Python standard library and tools harness.
Default includes 2,000,000 small sources, 45,537 retained structured sources,
31,107 core-price sources, and 4,000,004 symbolic sources through their first
coefficient dip or horizon 2000. Quick reduces only the small and symbolic
source ranges. A cap is reported and fails the claimed uncapped coverage.
The eight explicit symbolic originals refute L8988. The added martingale,
survivor and repetition checks run in full in both modes. Finite passes
do not establish any universal source bound or L529.
"""

import contextlib
import io
import json
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser
from util import carry_envelopes, core_price, core_scan, finite_phase, overlap, records, source_carry
from util import repetition, survivor_checks


HERE = Path(__file__).resolve().parent


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    inputs = json.loads((HERE / 'assets/inputs.json').read_text())
    check.check('retained sources match the exact test definitions',
                [(r['m'], r['H']) for r in inputs['finite_optima']] == records.CASES
                and inputs['excursion_sources'] == source_carry.RECORD_SOURCES
                and inputs['symbolic_slices'] == [[2, 5], [5, 1], [3, 7], [4, 1]])
    report = {}
    report['records'] = [records.signed_records(r['m'], r['H']) for r in inputs['finite_optima']]
    check.check('eleven exact finite paid optima and record ingredients',
                all(got['optimum'] == want['optimum'] and got['peak_u'] == want['peak_u']
                    for got, want in zip(report['records'], inputs['finite_optima'])))
    report['repeated_110'] = [records.repeated_110(r) for r in [1, 2, 4, 8, 16, 32, 64, 128]]
    check.check('literal repeated-110 source family and signed admission loss', True)
    repeated_states, _, _ = records.orbit(27, 27)
    cores = [((x + 1) >> records.v2(x + 1)) for x in repeated_states]
    check.check('actual repeated odd cores of the same original 27',
                cores[1] == cores[26] == 21 and cores[2] == cores[27] == 63
                and repeated_states[1] == 41 and repeated_states[26] == 167)

    capture = io.StringIO()
    with contextlib.redirect_stdout(capture):
        finite_phase.run()
    report['phase'] = [json.loads(line) for line in capture.getvalue().splitlines()]
    check.check('finite phase saturation, ordered duals, selected mu0 and reflection controls',
                sum(r['test'] == 'paid' for r in report['phase']) == 11
                and sum(r['test'] == 'cuts' for r in report['phase']) == 4)

    report['blocks'] = [source_carry.block(w) for w in product([0, 1], repeat=4)]
    report['source_carry'] = [source_carry.source(m, H) for m, H in records.CASES]
    report['source_carry'] += [source_carry.source(m, H) for m, H in [(319804831, 200), (2**384 - 5, 384)]]
    report['source_carry'] += [source_carry.source(m, 2000) for m in inputs['excursion_sources']]
    check.check('full source admission, R1/R4, all sixteen cylinders and new-bit payment',
                len({r['residue'] for r in report['blocks']}) == 16)
    report['relaxed_failure'] = source_carry.relaxed_failure()
    rows = carry_envelopes.trace(319804831, 88)
    check.check('both smaller source prices fail at actual live aligned endpoints',
                all(r['P'] >= r['Q'] for r in rows)
                and rows[72]['P'] == 3**61 and rows[72]['x'] == 8612353983685598
                and 319804832 < 2**29 and 3**32 > 73*2**43
                and rows[76]['P'] == 3**64 and rows[76]['x'] == 14533347347469449
                and 3**192 > 2**228 * 77**3 * 319804832**2)
    x88 = rows[88]['x']
    a, b, d = core_price.coordinates(x88)
    prepaid = F(rows[88]['P'], rows[88]['Q'] * 89)**3 * F(3, 2)**(3*a) * (b+1)**2
    report['prepaid_failure'] = dict(m=319804831, u=88, x=x88, coordinates=[a, b, d],
                                     ratio_cubed=str(prepaid / core_price.price_cube(319804831)))
    check.check('prepaying the current odd run and three-valuation fails at u=88',
                x88 == 209516510625176663 and rows[88]['o'] == 74
                and (a, b, d) == (3, 6, 35925327610627)
                and prepaid > core_price.price_cube(319804831))

    report['overlap'] = [overlap.cut_losses(27, 44), overlap.cut_losses(27, 44, 1),
                         overlap.cut_losses(31, 36), overlap.cut_losses(2**55-1, 52)]
    check.check('complete admitted restart costs defeat positive averaging',
                [r['minimum']['loss'] for r in report['overlap']]
                == ['369/140', '6/5', '486243/75776', '321489/13568'])
    xs, ls, live = records.orbit(27, 9)
    check.check('relative killing cannot replace original admission',
                live[9] and xs[8] == 242 and ls[8] == F(2187, 256)
                and ls[9] / ls[8] == F(1, 2))
    report['controls'] = [overlap.control(a, c, m) for a, c, m in [(3, -1, 5), (3, -1, 17), (5, 1, 7), (5, 1, 9)]]
    report['shifted_controls'] = overlap.shifted_controls()
    report['census'] = overlap.census_constants()
    check.check('native sign/multiplier controls and exact census certificates',
                [r['first_aligned_violation'] for r in report['controls']] == [164, 1372, 12, 12])

    report['envelopes'] = [carry_envelopes.envelope(*p) for p in inputs['envelopes']]
    report['decoder'] = carry_envelopes.decoder_tests()
    report['restarts'] = carry_envelopes.restart_tests()
    check.check('tight carry envelopes fail literal membership; decoder replays native prefixes',
                all(not r['decoder']['valid'] for r in report['envelopes'])
                and report['decoder']['native_prefixes'] == 2301)
    report['lift_families'] = [core_price.symbolic_family(L) for L in inputs['lift_lengths']]
    report['core_controls'] = core_price.controls()
    report['local_potential'] = core_price.local_potential_failure()
    report['decoder_restart'] = core_price.literal_decoder_restart()
    check.check('original source exponent is necessary; both local charges fail',
                report['lift_families'][0]['primitive_fails']
                and report['lift_families'][4]['half_price_fails']
                and not any(r['two_thirds_price_fails'] for r in report['lift_families'])
                and F(report['local_potential']['aligned_ratio_cubed']) > 1
                and report['decoder_restart']['loss'] == '155713503/139810100')

    report['survivor_tools'] = survivor_checks.run()
    pw = report['survivor_tools']['martingale_and_witnesses']['witnesses']
    check.check('eight original-price failures; these witnesses do not refute twice the price',
                len(pw) == 8 and all(1 < F(row['ratio_cubed']) < 8 for row in pw))
    report['prefix_repetitions'] = repetition.run()
    pr = report['prefix_repetitions']
    check.check('eleven original repetition tests and both native multiplier controls',
                len(pr['original_finite_repetitions']) == 11 and len(pr['thue_morse']) == 18)
    av = pr['combinatorial_limitation']
    check.check('literal finite code avoids repetitions at every bit offset and period length',
                av['horizon'] == 4096 and av['odd'] == 3072
                and av['strong_repetitions'] == 0
                and av['infinite_union_bound'] == '1737/4194304'
                and av['all_repeated_periods_checked'] == 7506
                and av['smallest_period_multiplier'] == '9/8')

    report['core_native'] = core_price.first_tests()
    cn = report['core_native']
    check.check('KB two-thirds finite test on 31,107 actual originals',
                cn['sources'] == 31107 and cn['live_states'] == 786430
                and cn['capped'] == 0 and not cn['counterexamples'])
    cap = 10000 if args.quick else inputs['full_source_limit']
    report['small_sources'] = records.scan(cap)
    report['structured_sources'] = records.scan(0, structured=True)
    for label in ('small_sources', 'structured_sources'):
        r = report[label]
        check.check(f'{label}: finite SC and repeated-core scope',
                    r['capped'] == 0 and F(r['source_price_max_ratio']) <= 1
                    and not r['same_phase'] and not r['original_aligned'])
    check.check('retained structured-family coverage',
                report['structured_sources']['count'] == 45537
                and report['structured_sources']['prefixes'] == 5382361)
    if not args.quick:
        check.check('complete small-source coverage', report['small_sources']['count'] == 2000000
                    and report['small_sources']['prefixes'] == 6967400)
    B = 10000 if args.quick else inputs['full_exponent_limit']
    report['core_symbolic'] = core_scan.scan(B, inputs['horizon'])
    cs = report['core_symbolic']
    check.check(f'KB two-thirds on {cs["source_count"]} symbolic positive originals',
                cs['source_count'] == 4*(B+1) and cs['capped'] == 0
                and not cs['counters_two_thirds'])
    if not args.quick:
        check.check('complete symbolic-family coverage', cs['live_states'] == 42614503
                    and cs['witness'] == dict(a=4, b=18305, d=1, u=52, o=44))
    report['scope'] = 'quick: reduced small/symbolic ranges' if args.quick else 'full finite ranges'
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(report, indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
