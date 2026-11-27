"""Exact finite evidence for signed carry transport and priced packet rewrites.

Uses integer and Fraction arithmetic; defaults to every declared finite domain.
These checks supplement the symbolic proofs and establish no infinite occurrence.
"""
import json
from pathlib import Path

from tools import evidence_parser
from util import bank, histories, precision, returns, shadow, transfer
from util.checks import checker, require


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results = {}
    try:
        results['histories'] = histories.run()
        require(results['histories']['negative_growth']['steps'] == 151039,
                'negative segment transition domain')
        require(results['histories']['negative_growth']['segments'] == 6274,
                'negative segment count')
        results['returns'] = returns.run()
        require(all(r[k]['complete'] and r[k]['first_repeat'] == 1
                    for r in results['returns']['records'] + results['returns']['paid']
                    for k in ['source_complete', 'companion_complete']),
                'declared return realizations converge to one')
        success = results['returns']['paid'][-1]
        require(success['n'] == 1232715743494143,
                'literal signed-merger original source')
        require(success['first_normalized_merge'] ==
                {'j': 39, 'x': 2218513612153221997, 's': 0, 'q': 0},
                'literal signed-merger endpoint')
        results['transfer'] = transfer.run()
        require(results['transfer']['runs_checked'] == 18907,
                'complete bounded-scale run domain')
        require(results['transfer']['runs_with_zero'] == 16469 and
                results['transfer']['runs_without_zero'] == 2438,
                'zero and nonzero centered blocks')
        require(results['transfer']['envelope_selection_checks'] == 552,
                'complete-history envelope selections')
        require(results['transfer']['proper_merger']['envelope_pairs'] == 331,
                'complete paid-merger envelope comparisons')
        require(set(results['transfer']['control_center_checks'].values()) == {4608},
                'three control recurrence domains')
        results['precision'] = precision.run()
        require(len(results['precision']['plateaus']) == 9,
                'all specified fixed-source precision plateaus')
        require(all(r['source_complete']['complete'] and
                    r['companion_complete']['complete'] and
                    r['source_complete']['first_repeat'] == 1 and
                    r['companion_complete']['first_repeat'] == 1
                    for r in results['precision']['plateaus']),
                'plateau histories complete to first repeat')
        require(len(results['precision']['repaired_paid_packets']) == 30,
                'thirty priced rewrite witnesses')
        results['bank'] = bank.run()
        require(results['bank']['tested_candidates'] == 126,
                'paid reset bank candidate domain')
        require(sum(bool(r['hits']) for r in results['bank']['cases']) == 10,
                'ten finite-horizon bank successes')
        results['shadow'] = shadow.run()
        row = next(r for r in results['shadow']['complete_histories'] if r['source'] == 3)
        require(str(row['finite_shadow_rises']['lambda']['values'][0]) == '32/9' and
                str(row['finite_shadow_rises']['lambda']['values'][1]) == '16/3',
                'terminal-killed shadow counterexample')
    except (ArithmeticError, ValueError, RuntimeError, KeyError, StopIteration) as error:
        checker.check('all declared obligations complete', False, str(error))
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(results, indent=2, default=str) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
