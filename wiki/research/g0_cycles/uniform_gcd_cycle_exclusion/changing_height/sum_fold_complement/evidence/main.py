"""Exact checks for the sum-fold complement, including full finite graphs.

Default: all sections, Python integers/Fraction, no external data or binaries.
See the evidence index for the mathematical clauses and noncomputational gaps.
"""

from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--section', default='all',
        choices=['all', 'normalization', 'height', 'bounds', 'graphs', 'controls'],
    )
    args = parser.parse_args()
    checker = Checker()
    local = Path(__file__).resolve().parent / 'util'
    sys.path.insert(0, str(local))
    sections = {
        'normalization': ['exact_tools', 'return_ring'],
        'height': ['height_fiber'],
        'bounds': ['certificates', 'single_reversal_words', 'certified_r17'],
        'controls': ['tail_parameter', 'first_tests', 'full_phase_control'],
    }
    for section, scripts in sections.items():
        if args.section not in ('all', section):
            continue
        for script in scripts:
            if args.quick and script in ('certified_r17', 'first_tests', 'full_phase_control'):
                print('Reduced coverage: omitted', script, flush=True)
                continue
            try:
                runpy.run_path(str(local / (script + '.py')), run_name='__main__')
            except Exception as error:
                checker.check(script + ': ' + str(error), False)
            else:
                checker.check(script + ': every exact obligation', True)
    if args.section in ('all', 'graphs'):
        factors = runpy.run_path(str(local / 'bucket_certificates.py'))
        from reduced_graph import closure

        inputs = [
            (35, 3937, 3469, 12, 9562001),
            (35, 122921, 110242, 19, 3228744925),
            (39, 4529623, 4059113, 24, 2269580152919),
            (43, 2099863, 1881234, 22, 398559120227),
        ]
        for height, primes, expected in [
            (35, [31, 71, 127, 122921], {0: 71, 1: 3937, 3: 122921}),
            (39, [7, 79, 8191, 121369], {0: 121369, 1: 4529623}),
            (43, [431, 9719, 2099863], {0: 4188889, 1: 2099863}),
        ]:
            buckets = {}
            for prime in primes:
                power = factors['order_two_part_of_three'](prime)
                buckets[power] = buckets.get(power, 1) * prime
            checker.check('complete order buckets at height ' + str(height), buckets == expected)
        if args.quick:
            print('Reduced graph coverage: only height 35, forcing 3937', flush=True)
            inputs = inputs[:1]
        for height, forcing, vertices, valuation, maximum in inputs:
            result = closure(height, forcing)
            checker.check(
                f'complete graph H={height}, c={forcing}',
                (result['vertices'], result['max_valuation'],
                 result['max_absolute_state'], result['reversal_edges'])
                == (vertices, valuation, maximum, 0),
            )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
