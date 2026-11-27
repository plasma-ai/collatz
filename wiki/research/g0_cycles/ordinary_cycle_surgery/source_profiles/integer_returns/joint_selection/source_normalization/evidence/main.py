"""Replay source normalization, exact native graph obstructions, and repairs.

Run from the repository root with Python -O. Every default leg runs; there
is no quick mode. Inputs are the five local assets/*.json files, containing
explicit exponent words and one pair of repair indices. The helpers rebuild
all source integers and exact exponents. No stored success is an input.
Intermediate reports are regenerated in ignored output/ before consumption.

The complete graph scans, inverse-height reduction and pair-tree coverage
are justified on the owning pages. The finite normalizer and control checks
illustrate the written uniform identities, and do not prove ordinary cycle
selection or L526. Single threaded; below 2 GiB; normally a few minutes.
"""
from __future__ import annotations

import contextlib
import io
import json
from fractions import Fraction
from pathlib import Path
import sys
from time import perf_counter

sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))

from tools import Checker, evidence_parser
import quotient_graph_replay as graphs
import quotient_ladder_replay as ladders
import quotient_two_prime_tree as pairs
import quotient_joint_first_test as joint
import position_charge_probe as positions
import quotient_residue_probe as residues
import full_source_normalizer_replay as normalizer
import nonbinary_predecessor_probe as predecessor
import nonbinary_predecessor_repair as fibres
import predecessor_scaled_scan as scaled
import predecessor_cross_level_probe as cross
import predecessor_mixed_pair_probe as mixed
import predecessor_control_replay as controls
from quotient_graph_probe import HERE, OUTPUT, require, source


def result(name):
    return json.loads((OUTPUT / (name + ".json")).read_text())


def graph_check():
    r = graphs.replay()
    require(r['vertices'] == r['topological_vertices'] == 127,
            'full quotient graph is acyclic')
    (OUTPUT / 'quotient_graph_replay_results.json').write_text(json.dumps(r, indent=2)+'\n')
    ladders.main()
    print('Fully stripped graph: 127 vertices, 336 edges; ladder: 306 vertices, 1223 edges.')


def normalization_check():
    n = normalizer.ordinary_laws()
    m = normalizer.unit_core()
    clock, potential = normalizer.clock_test()
    require([r['q_steps'] for r in clock] == [5, 20, 44, 109], 'finite actual stopping lengths')
    require(Fraction(potential) == Fraction(256, 243), 'exact potential counterexample')
    print('Normalizer cases:', n, 'unit-core cases:', m, 'stopping clocks:', [r['q_steps'] for r in clock])


def position_check():
    positions.main()
    r = result('position_charge_results')
    require(all(not row['zero_reachable'] for name in ['pole17', 'failed_diagonal'] for row in r[name]),
            'all tested high-letter placements fail native admission')
    require(any(row['affine_span_step'] == 1 for name in ['pole17', 'failed_diagonal'] for row in r[name]),
            'full affine span does not imply a choice')


def fibre_check():
    w = json.loads((HERE / 'nonbinary_predecessor_word.json').read_text())['word']
    r = predecessor.inspect(w)
    require((r['K'], r['A'], r['G']) == (306, 485, 1), 'nonbinary primitive source counts')
    require(sum(e > 1 for e in w) == 178 and max(w) == 3, 'nonbinary original rank')
    require(Fraction(r['min_source']) > 33 and Fraction(r['min_seed']) > 1, 'whole source and retraction guards')
    require(len(r['off_cycle']) == 1 and r['off_cycle'][0]['phase'] == 0, 'sole off-source canonical predecessor')
    require(Fraction(r['off_cycle'][0]['nearest_source_gap']) > 1517, 'canonical literal gap')
    fibres.main()
    small = result('nonbinary_predecessor_repair')
    require((small['bounded_seeds'], small['off_source_seeds']) == (1001, 695), 'complete direct family count')
    require(not small['near_off_seeds'] and Fraction(small['nearest_off_source_ratio']) > 231,
            'all-height direct separation')
    require(small['min_pair']['small'] and not small['zeros'], 'nonzero subunit cross-fibre pair')
    shift = small['short_shift']
    require((shift['G'], shift['c']) == (5, 2617), 'small source conductor')
    require([s['shift'] for s in shift['shifts'] if s['admitted']] == [0, 2], 'all cyclic high-part shifts')
    require(all(s['highs'] >= 3 for s in shift['shifts']), 'cyclic shifts are not strict')
    p = shift['all_permutations']
    require(p['placements'] == 36 and len(p['strict_rows']) == 1, 'all distinct high-part placements')
    require(p['strict_rows'][0]['numerator'] == 112663 and not p['strict_rows'][0]['admitted'],
            'unique strict target is not admitted')
    scaled.main()
    rr = result('predecessor_scaled_scan_result')
    require([v['full_bounded_predecessor_count'] for v in rr] == [1001, 5610005], 'complete inverse-height counts')
    require([v['scaled_copies'] for v in rr] == [918, 46803], 'three copies per phase')
    require([(v['K'], v['A'], v['G']) for v in rr] == [(306, 485, 1), (15601, 24727, 1)], 'native counts and content one')
    ww = json.loads((HERE / 'quotient_large_control_word.json').read_text())['word']
    require(set(ww) == {1, 2}, 'large word is binary')
    require(all(v['examined_window_candidates'] == v['K'] and not v['off_source_near_candidates'] for v in rr),
            'only original phases are near any source phase')


def difference_check():
    # Exhaustive small-pair calibration before the large residue-tree uses.
    pairs.main()
    joint.main()
    r = result('quotient_joint_first_test')
    require([v['small'] for v in r] == [True, True, False], 'subunit pair bound fails on large source')
    require(r[2]['one_row'] and 5 < Fraction(r[2]['d_ratio']) < 6, 'large joint return repair')
    residues.main()
    rr = result('quotient_residue_results')
    require(rr['own']['coupled_H_floor'] and Fraction(rr['own']['minimum_H_ratio']) > 62, 'same-source coupled floor')
    require(all(any(row['strict'] for row in case['rows']) for case in rr.values()), 'finite residue repairs')
    mixed.main()
    r = result('predecessor_mixed_pair_result')
    require(r['tested_pairs'] == 385441 and 6 < Fraction(r['exact_ratio']) < 7, 'complete genuinely mixed pair test')
    require(r['excursion']['exponents'] == [2, 1, 2, 3, 3, 1, 3] and r['excursion']['subunit'], 'paid seven-row excursion')
    cross.main()
    r = result('predecessor_cross_level_result')
    require(r['seeds'] == 31202 and 9 < Fraction(r['min_pair']['ratio']) < 10, 'two-level small-pair bound fails')
    require(not r['min_pair']['small'] and not r['min_pair']['one_row'], 'one-row repair also fails here')
    require(Fraction(r['raw_minimum']) == Fraction(r['min_pair']['ratio']), 'two-level enlargement does not improve minimum')
    controls.main()
    require(result('predecessor_control_result')['identity_checks'] == 40078, 'all signed and multiplier-five identities')


def main():
    args = evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=getattr(args, 'quiet', False))
    started = perf_counter()
    for label, run in [('quotient_and_ladder_graphs', graph_check),
                       ('ordinary_normalizer_and_unit_core', normalization_check),
                       ('position_charges_and_admission', position_check),
                       ('all_height_inverse_families', fibre_check),
                       ('paid_differences_and_literal_controls', difference_check)]:
        transcript = io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                run()
            checker.check(label, True)
            print(transcript.getvalue().strip())
        except Exception as exc:
            checker.check(label, False, f'{type(exc).__name__}: {exc}')
            print(transcript.getvalue().strip())
    print(f'elapsed seconds: {perf_counter()-started:.1f}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
