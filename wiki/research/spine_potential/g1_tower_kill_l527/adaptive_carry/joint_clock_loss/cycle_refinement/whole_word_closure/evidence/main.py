"""Exact replay of closure repairs and their stated finite minima.

Full coverage: 291 integer cycles, nine rational constructions, the false
real-constraint collapse, repeated-word identities, 93 complete two-toll
minima, 29 constant-exponent minima and four strict-run censuses through
10,000,000. Quick mode omits only the four large strict-run censuses.
No cycle is claimed to be an actual orbit; no finite plateau is a bound.
"""

import json
import sys
from fractions import Fraction
from math import prod
from pathlib import Path

from tools import Checker, evidence_parser
from util.common import (
    check_cluster, check_mean, check_one_toll, check_repetitions,
    check_two_tolls, close_integer, parent_arithmetic, require,
)
from util.constant import checks, product_search, runs, two_edge
from util.modular import check as modular_checks
from util.rational import balanced, close

HERE = Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)


def read(name):
    return json.loads((HERE/'assets'/name).read_text())


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    parent = parent_arithmetic()
    require(modular_checks() == 295, '295 small minima and 1000 rectangle checks')
    checker.check('modular optimization agrees with complete small enumeration', True)
    expected = {'attack_cycles.json': 66, 'word_splices.json': 27,
                'free_closures.json': 29, 'radix_branches.json': 48,
                'radix_controls.json': 16, 'two_toll_minima.json': 24,
                'spread_minima.json': 60, 'cluster_minima.json': 21}
    total = minima = 0
    baseline_cache = {}
    for name, count in expected.items():
        rows = read(name)
        require(len(rows) == count, 'declared witness coverage '+name)
        for row in rows:
            q, sign, h = row['q'], row['sign'], row['h']
            es = close_integer(row['parameters'], q, sign, h)
            _, P = check_mean(es, row['mean'])
            if row['kind'] == 'two_boundary':
                word = [dict(D=e['D'], K=e['K'], C=e['C']) for e in es[1:-1]]
                answer = parent.embed(word, es[0]['D'], es[0]['K'], es[-1]['D'], es[-1]['K'], q, sign)
                require(answer is not None and answer['product'] == P, 'full two-boundary minimum')
            if row['kind'] == 'one_toll':
                check_one_toll(es, q, sign)
            if row['kind'] == 'two_toll':
                check_two_tolls(es, *row['indices'], q, sign)
                minima += 1
            if 'cluster_block' in row:
                check_cluster(es, q, sign, row['cluster_block'])
            if row.get('spread_test'):
                a, b = q**es[0]['D'], 1 << es[0]['K']
                require(P > max(a, b)**(len(es)-2), 'stated finite separated-support test')
            if row['kind'] in ('paid_radix', 'bounded_radix'):
                a, b = q**h, 1 << h
                require(es[0]['m'] == es[-1]['n'] == 1, 'source-one radix closure')
                require(es[-1]['K'] == row['terminal_K'], 'terminal binary exponent')
                require(all(e['K'] == h for e in es[1:-1]), 'fixed interior binary exponent')
                require(all(e['C'] < 2*row['L']*a for e in es[1:]), 'nonentry toll bound')
                if row['kind'] == 'bounded_radix':
                    bound = 2*row['L']*a if sign == 1 else q*b*((2*a+a-b-1)//(a-b))+2*a
                    require(es[0]['C'] < bound, 'bounded entry toll')
                key = q, sign, h, row['terminal_K']
                if key not in baseline_cache:
                    baseline_cache[key] = len(parent.construct(key[3], h, q, sign))
                require(baseline_cache[key] == row['baseline_t'], 'original radix comparison period')
            total += 1
        checker.check(name+' integer cycles and rational mean enclosures', True)
    require(total == 291 and minima == 93, 'full cycle and product-minimum coverage')

    for row in read('attack_cycles.json')[:5]:
        es = close_integer(row['parameters'], row['q'], row['sign'], row['h'])
        check_repetitions(es[1:-1], row['q'], row['sign'])
    checker.check('five words at six repetition counts, with exact fixed-point coordinates', True)

    counter = close(3, 1, [1, 1], [4, 4], [1, 17])
    require(counter == [Fraction(275, 247), Fraction(67, 247)], 'false real-collapse witness')
    for row in read('rational_inputs.json'):
        result = balanced(**row)
        require(result['noninteger'], 'stated finite rational examples are nonintegral')
    checker.check('nine rational constructions and exact real-collapse counterexample', True)

    checks()
    products = read('constant_products.json')
    require(len(products) == 29, 'constant-exponent coverage')
    for row in products:
        if 'stationary_product' in row:
            result = two_edge(row['q'], row['D'], row['K'], row.get('sign', 1))
        else:
            result = product_search(row['q'], row['D'], row['K'], row['t'])
        require(result['minimum_product'] == row['minimum_product'], 'constant-exponent full product minimum')
    checker.check('29 complete fixed-exponent product minima', True)
    if args.quick:
        print('REDUCED COVERAGE: four strict-run censuses through 10,000,000 omitted.')
    else:
        rows = read('constant_runs.json')
        require(len(rows) == 4, 'strict-run coverage')
        for row in rows:
            result = runs(row['D'], row['K'], row['limit'])
            require(result == row, 'complete finite strict-run census')
        checker.check('four strict-run censuses through 10,000,000', True)
    checker.check('gap-one exception to clustered correction bound',
                  len(close_integer([[1, 2, 1]]*200, 3, 1, 1)) == 200)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
