"""Exact finite checks of signed phase precision and original-source forcing.

Full domain: C=64, S=6 and forty spike exponents for 3x+1, 3x-1 and
5x+1, every resulting signed reference seed, and the named actual histories.
Uses integers and Fraction arithmetic. Runtime is about one minute.
The infinite conditional theorem is proved symbolically, not by this census.
"""
import json
from pathlib import Path

from tools import evidence_parser
from util.checks import checker, require
from util.phases import run


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results = {}
    try:
        results = run()
        domains = {
            '3x+1': (8185, 327400, 3584),
            '3x-1': (8185, 327400, 3584),
            '5x+1': (8189, 327560, 5120),
        }
        for name, expected in domains.items():
            row = results['spikes'][name]
            require(tuple(row[key] for key in
                          ['state_count', 'spike_checks', 'distinct_signed_K']) == expected,
                    name + ' declared state and exponent domain')
        ternary = results['spikes']['3x+1']['signed_classification']
        require(ternary == {
            'cycle:1': 1783, 'cycle:-1': 593, 'cycle:-7,-5': 577,
            'cycle:-91,-61,-55,-41,-37,-25,-17': 631,
        }, 'finite ternary signed reference classification')
        require(results['spikes']['3x-1']['signed_classification'] == {
            'cycle:-1': 1783, 'cycle:1': 593, 'cycle:5,7': 577,
            'cycle:17,25,37,41,55,61,91': 631,
        }, 'positive control cycles survive negation')
        require(results['spikes']['5x+1']['signed_classification'] == {
            'cycle:1,3': 56, 'cycle:13,33,83': 93, 'cycle:17,27,43': 17,
            'cycle:-1': 254, 'unclassified:2000-step cutoff': 4700,
        }, 'finite quinary classification retains unresolved cutoff cases')
        exits = results['source_dependent_exit']
        require(exits[0]['x'] == 1 and exits[1]['x'] == 3 and
                [exits[i]['next_actual_e'] for i in [0, 1]] == [2, 5],
                'identical phase entry data have distinct source-dependent exits')
        require([r['shortcut_steps_to_1'] for r in results['complete_histories']]
                == [0, 5, 70, 16, 30, 105, 334, 335, 340],
                'complete fixed positive history domain')
        require(len(results['arbitrary_shallow_spikes']) == 12,
                'all shallow spike constructions')
        require(len(results['forcing_budget']) == 12,
                'all original-source forcing tests')
        require([r['first_cap_exit'] for r in results['forcing_budget']
                 if r['X'] == 27 and r['h'] in [32, 128]] == [26, 26],
                'literal multiplier-minimum forcing exits')
    except (ArithmeticError, ValueError, RuntimeError, KeyError, StopIteration) as error:
        checker.check('all declared obligations complete', False, str(error))
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
