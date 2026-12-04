"""Replay exact cycle witnesses, pruning counterexamples and radix first tests.

Default: seven retained high-mean cycles; six complete refinement censuses;
twelve complete fixed-exponent two-bank censuses; fifteen fixed-word boundary
optimizations; 456 deterministic radix cycles; 70 prescribed-prefix cycles;
24 arbitrary-bank one-step cases; fifteen endpoint-price path examples.
This is author evidence. It does not check any asymptotic compression claim.
"""

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser
from util.arithmetic import (
    check_cycle, construct, embed, log_two, mean_exceeds, mean_interval,
    odd_residue, paid_path, refinement_minima, require, strip, three_edge_minima,
)


HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE/'assets'/name).read_text())


def check_mean(edges, q, sign, h, enclosure):
    N, D, P = check_cycle(edges, q, sign, h)
    lo, hi = mean_interval(N, P, len(edges))
    if enclosure is not None:
        require(Fraction(enclosure[0]) <= lo <= hi <= Fraction(enclosure[1]),
                'claimed rational mean enclosure')
    return N, D, P


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    finite = read('finite_cycles.json')
    for row in finite:
        N, _, P = check_mean(row['edges'], 3, 1, row['h'], row['mean_interval'])
        checker.check(row['name']+' exact mean margin',
                      mean_exceeds(N, P, len(row['edges']), Fraction(row['lower_bound'])))
    three = next(r for r in finite if r['name'] == 'paid_three')['edges']
    checker.check('paid first toll is not the least binary residue',
                  three[0]['C'] > (1 << three[0]['K']))

    for row in read('refinement_cases.json'):
        expected = {int(t): P for t, P in row['minima'].items()}
        checker.check('complete refinement '+str((row['D'], row['K'], row['h'], row['q'])),
                      refinement_minima(row['D'], row['K'], row['h'], row['q']) == expected)
    for K in (4, 8, 12, 16, 20):
        for q, C in ((3, 5), (5, 3)):
            d, n = paid_path(q, C, K)
            require((n << K) == q**d+C, 'paid source-one edge')
        d = 1 << (K-2)
        value = 3**d-1
        require(value % (1 << K) == 0 and value % (1 << (K+1)) != 0,
                'negative control exact binary valuation')
        require(gcd(value >> K, 6) == 1, 'negative control natural bank')
    checker.check('15 endpoint-price path counterexamples', True)

    cases = read('endpoint_cases.json')
    for i, row in enumerate(cases):
        q, s = row['q'], row['sign']
        full, endpoint = three_edge_minima(row['Ds'], row['Ks'], q, s)
        checker.check(f'complete fixed-exponent census {i}',
                      full == row['minimum_product'] < endpoint == row['endpoint_product'])
        for key in ('minimum_edges', 'endpoint_edges'):
            _, _, P = check_cycle(row[key], q, s)
            require(P == row['minimum_product' if key == 'minimum_edges'
                             else 'endpoint_product'], 'saved minimizer product')
        es = row['minimum_edges']
        word = [{k: es[1][k] for k in ('D', 'K', 'C')}]
        result = embed(word, es[0]['D'], es[0]['K'], es[2]['D'], es[2]['K'], q, s)
        checker.check(f'whole-word boundary repair {i}',
                      result is not None and result['product'] == full)
    for q, s in ((3, 1), (3, -1), (5, 1)):
        row = next(r for r in cases if (r['q'], r['sign']) == (q, s))
        word = [{k: e[k] for k in ('D', 'K', 'C')} for e in row['minimum_edges']]
        d, k = (1, 1) if s == -1 else ((1, 2) if q == 3 else (1, 3))
        result = embed(word, d, k, d, k, q, s)
        checker.check(f'three-edge interior, q={q}, sign={s}', result is not None)

    radix = read('radix_cases.json')
    expected = {(q, s, h, (1 << j)+offset)
                for q, s in ((3, 1), (3, -1), (5, 1))
                for h in (1, 2, 4, 10, 100)
                for j in range(6, 16 if (q, s) == (3, 1) else 13)
                for offset in (0, 1, 3, 7)
                if (1 << j)+offset >= h and (1 << ((1 << j)+offset)) > 2*q**h}
    checker.check('declared full radix input set', len(radix) == 456 and
                  {(r['q'], r['sign'], r['h'], r['terminal_K']) for r in radix} == expected)
    count = 0
    for row in radix:
        if args.quick and row['terminal_K'] > 256:
            continue
        q, s, h = row['q'], row['sign'], row['h']
        es = construct(row['terminal_K'], h, q, s)
        N, D, _ = check_mean(es, q, s, h, row['mean'])
        require((len(es), N, D) == (row['t'], row['N'], row['D']), 'radix totals')
        if q == 3 and s == 1 and len(es) > 2:
            A, B = sum(e['D'] for e in es[1:-1]), sum(e['K'] for e in es[1:-1])
            require(es[0]['C'] < (1 << (es[0]['K']+B)), 'first boundary shift size')
            require(es[-1]['C'] < 3**(es[-1]['D']+A), 'last boundary shift size')
        count += 1
    checker.check(f'{count} radix cycles and rational mean enclosures', count > 0)

    prefixes = read('prefix_cases.json')
    computed, skipped = set(), 0
    for q, s in ((3, 1), (3, -1), (5, 1)):
        for h in (1, 2, 4, 10):
            for L in (h, h+2, h+4, h+6):
                k, order = log_two(s*((1 << h)+q**h), q, h+L)
                for lift in (0, 1, 2):
                    K = (k-h) % order+lift*order
                    if K < h or K < (2*q**h).bit_length():
                        continue
                    if K > 65536:
                        skipped += 1
                    else:
                        computed.add((q, s, h, L, K))
    checker.check('declared prefix inputs and omitted large exponents', skipped == 73 and
                  len(prefixes) == 70 and
                  {(r['q'], r['sign'], r['h'], r['L'], r['K']) for r in prefixes} == computed)
    count = 0
    for row in prefixes:
        if args.quick and row['K'] > 1024:
            continue
        q, s, h = row['q'], row['sign'], row['h']
        es = construct(row['K'], h, q, s)
        check_mean(es, q, s, h, row['mean'])
        require(len(es) == row['t'], 'prefix period')
        require(es[-1]['C'] == 1 and es[-1]['D'] == h, 'closing prefix')
        if len(es) > 2:
            require(es[-2]['C'] == 1 and es[-2]['D'] >= row['L'], 'forced valuation')
        count += 1
    checker.check(f'{count} entire prescribed-prefix cycles', count > 0)

    for q in (3, 5):
        for h in (1, 2, 4, 10):
            a, b = q**h, 1 << h
            C = q*b-1
            for multiple in (1, 2, 4):
                L = b*multiple
                n, remainder = divmod(q**L+C, b)
                require(remainder == 0 and gcd(n*C, 2*q) == 1, 'one-step bank unit')
                require(0 < C < 2*a and odd_residue(b*n, a) == C, 'one-step selected toll')
                require(strip(b*n-C, q, h, a) == (1, L), 'one-step exact reduction')
    checker.check('24 arbitrary-height one-step counterexamples', True)
    checker.check('binary and ternary least-residue exclusions',
                  4*5 == 3*5+5 and 5 != (-3*5) % 4 and 16 == 3+13 and 13 != 16 % 3)
    if args.quick:
        print('REDUCED COVERAGE: larger radix and prefix exponents were not replayed.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
