"""Exact finite checks for actual carry absorption, depth transfer and paid tails.

Uses integer and Fraction arithmetic and the repository Checker. The complete
domains and limitations are stated on the evidence index; no infinite source
or useful-occurrence theorem follows from this finite computation.
"""
import json
from pathlib import Path

from tools import evidence_parser
from util import plateaus, prices, supplier, transfer
from util.checks import checker, require


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results = {}
    try:
        results['transfer'] = transfer.run()
        require(results['transfer']['graph_checks'] == {
            'transitions': 6138, 'subunit': 954, 'high_a1': 1304,
        }, 'declared transition domains')
        actual = results['transfer']['actual_subunit']
        require(actual['source_pairs'] == 16569, 'declared actual source pairs')
        require(actual['outcomes'] == {
            'merged': 1589, 'negative_carry': 14980,
        }, 'all subunit histories resolved at merge or a guard boundary')
        require(results['transfer']['depth_runs'] == {
            'S': 7, 'C': 5, 'exact_threshold': 513,
            'paths': 1287, 'max_a1_run': 7,
        }, 'finite depth-run check')
        results['plateaus'] = plateaus.run()
        require((results['plateaus']['source_pairs'],
                 results['plateaus']['actual_odd_steps']) == (576, 27360),
                'complete source-height plateau family')
        results['prices'] = prices.run()
        require((results['prices']['source_height_cutoff'],
                 results['prices']['sources_checked']) == (1276, 638),
                'complete improving-source height domain')
        cases = results['prices']['cases']
        require([len(row['rows']) for row in cases] == [2, 4, 59, 8, 15],
                'declared original prefixes')
        require(all(not row['improved'] for case in cases[:4]
                    for row in case['rows']), 'four scoped price negatives')
        first = next(row for row in cases[-1]['rows'] if row['improved'])
        require((first['t'], first['z'], first['best_source'], first['gain'])
                == (4, 2153, 447, '729/256'), 'opposite-entry branch certificate')
        results['supplier'] = supplier.run()
        supplied = results['supplier']['cases']
        require(len(supplied) == 62, 'all one-to-five-letter return words')
        outcomes = {end: sum(row['end'] == end for row in supplied)
                    for end in {row['end'] for row in supplied}}
        require(outcomes == {'merged': 5, 'negative_carry': 46,
                             'negative_excess': 11}, 'complete supplier outcomes')
        require(sum(row['first_cap4_bound5_exit'] is not None
                    for row in supplied) == 53, 'declared bounded-box exits')
        require(max(row['valid_coupled_odd_steps'] for row in supplied) == 34,
                'longest checked valid continuation')
        require(results['supplier']['nonmerging_exponent_checks'] == 2542,
                'nonmerging exponent-bound domain')
        success = next(row for row in supplied if row['source'] == 514176091)
        require((success['word'], success['companion'], success['smaller_source'],
                 success['end'], success['valid_coupled_odd_steps'],
                 success['last_original'], success['max_s_before_guard_failure'],
                 success['max_q_before_guard_failure']) ==
                ('VVVU', 4113408743, 361122303, 'merged', 19,
                 278282473, 4, '25/8'), 'literal successful paid merge')
        failure = next(row for row in supplied if row['source'] == 59047)
        require((failure['word'], failure['last_state'], failure['last_original'],
                 failure['last_companion'], failure['end']) ==
                ('U', [9, 25], 3941, 2017817, 'negative_carry'),
                'literal finite-prefix persistence failure')
    except (ArithmeticError, ValueError, RuntimeError, KeyError, StopIteration) as error:
        checker.check('all declared obligations complete', False, str(error))
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
