"""Exact finite checks for L5159--L5163 and the guarded inverse constructor.

Run from the repository root with uv run --no-sync python <this path>.
Uses exact integers and fractions, the repository Checker, and the local
assets. The full run recomputes seven whole-class negative searches and
the coupled E=8,12 searches; allow several minutes. --quick omits those
large searches, retaining the finite oracles, recorded literal witnesses,
excursion/payment checks, original-label occupation identities and controls.
These are author checks, not independent review or a convergence estimate.
No cached success or private files are read. Nothing is written.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser
from util.classes import search_class
from util.common import Q, all_smaller_incoming, bind, height, pi, require, shortcut, valuation
from util.cuts import fixed_cuts
from util.excursions import excursion_checks
from util.guards import parse
from util.oracle import forward_oracle, native_cycle_energies
from util.parser_checks import parser_checks
from util.records import record_checks
from util.reserve import reserve_actual, verify_incoming
from util.roots import roots
from util.search import search_root


ASSETS = Path(__file__).resolve().parent / 'assets'


def read_asset(name):
    return json.loads((ASSETS / name).read_text())


def check_oracles():
    cases = positives = 0
    for h in range(3, 128, 2):
        j = valuation(h + 1, 2)
        v = (h + 1) // 2**j
        if v % 3 == 0:
            continue
        for root in roots(j, v, 2):
            for excess in (0, 2, 4, 8):
                got = search_root(root['n'], h, root['a'], root['b'], excess)
                expected = forward_oracle(h, root['n'], root['b'] + excess)
                require(got['found'] == bool(expected), 'all-smaller-source forward oracle')
                require(got['found'] or got['complete'], 'finite oracle search completed')
                cases += 1
                positives += bool(expected)
    require((cases, positives) == (336, 282), 'declared single-source oracle scope')
    result = parser_checks()
    require(result == {'symbolic_searches': 138, 'forward_comparisons': 219,
                       'forward_positive': 181}, 'declared progression oracle scope')


def check_witnesses():
    data = read_asset('mergers.json')
    require({row['j'] for row in data} == {19, 55, 1459}, 'all three merger inputs')
    for row in data:
        j, v, root = row['j'], row['v'], row['root']
        actual = list(roots(j, v, root['layer']))[-1]
        require(actual == root, 'recomputed complete forward endpoint')
        p, word = row['partner'], row['word']
        require(0 < p < height((j, v)), 'witness is smaller than original source')
        require((word.count('1'), word.count('0')) == (row['q'], row['d']),
                'witness odd and even budgets')
        n = p
        for letter in word:
            require(n % 2 == int(letter), 'witness literal forward parity')
            n = shortcut(n)
        require(n == root['n'], 'witness actual endpoint')
        require(row['q'] <= root['b'] + row['excess'], 'witness permitted odd budget')
        cuts = fixed_cuts(j, v, root)
        if j == 55:
            require({c['k'] for c in cuts['hits'] if c['smaller']} == {51, 52},
                    'two smaller ladder cuts at 55')
        if j == 1459:
            require({c['k'] for c in cuts['hits'] if c['smaller']} == {1457, 1458},
                    'two smaller ladder cuts at 1459')
        if j == 19:
            c = Fraction(root['c'])
            for letter in reversed(word):
                c = (2*c+1)/3 if letter == '1' else 2*c
            require(c == Fraction(10211081, 3**14), 'W keeps its fractional carry')


def check_ladders():
    def trace(n, slope, carry, length):
        odd = 0
        for _ in range(length):
            if n % 2:
                slope, carry = 3*slope/2, (3*carry+1)/2
                odd += 1
            else:
                slope, carry = slope/2, carry/2
            n = shortcut(n)
        return n, slope, carry, odd

    for r, k, steps in [(55, 3, 25), (163, 7, 308), (487, 7, 177), (1459, 1, 22)]:
        z = 3**r
        e0, ek = valuation(z-1, 2), valuation(z//3**k-1, 2)
        other_steps = steps+e0-ek
        x = trace((z-1)//2**e0, Fraction(1, 2**e0), Fraction(-1, 2**e0), steps)
        y = trace((z//3**k-1)//2**ek, Fraction(1, 3**k*2**ek),
                  Fraction(-1, 2**ek), other_steps)
        require(x[:3] == y[:3], 'literal ladder and affine identity')
        require(x[3] == y[3]-k, 'ladder slope matching')
        depth = max(e0+steps, ek+other_steps)+1
        for lift in (3, 9):
            vv = 1+2**depth*lift
            zz = z*vv
            xx = trace((zz-1)//2**e0, Fraction(1, 2**e0),
                       Fraction(-1, 2**e0), steps)
            yy = trace((zz//3**k-1)//2**ek, Fraction(1, 3**k*2**ek),
                       Fraction(-1, 2**ek), other_steps)
            require(xx[:3] == yy[:3], 'lifted unit retains literal ladder')
    require(pi(31) == (5, 1) and pi(27) == (2, 7), 'mixed-unit counterexample states')
    require(shortcut(shortcut(shortcut(27))) == 31, 'mixed-unit OOE merger')


def check_excursion_fibers():
    for j, v, expected_trials in [(16, 28223, 282), (55, 1, 962),
                                  (163, 1, 8108), (24, 1104508127, 735)]:
        t = 2**j*v
        d = valuation(t-2, 3)
        u = (t-2)//3**d
        trials = 0
        for i in range(d+1):
            n = 1+4**i*3**(d-i)*u
            hits, count = all_smaller_incoming(pi(n), t-1)
            require(not hits, 'all alternate incoming fibers at excursion state')
            trials += count
        require(trials == expected_trials, 'complete incoming finite scope')
    require(valuation(2+4**4*22834846, 3) == 1, 'hard source secondary valuation')
    require(height((2, 974286763))+1 == 3897147052 > 1849622528,
            'hard source excursion grows')


def check_corner_searches():
    data = read_asset('corners.json')
    require(len(data) == 7, 'seven whole binary classes')
    for row in data:
        j, v, root = row['j'], row['v'], row['root']
        require(list(roots(j, v, root['layer']))[-1] == root, 'corner actual endpoint')
        result = search_class(j, v, root)
        require(result['complete'] and not result['found'], 'exhausted whole-class odd reserve')
        cuts = fixed_cuts(j, v, root)
        require(all(c['k'] >= j for c in cuts['hits']), 'all fixed cuts are non-smaller')
        print('whole-class negative:', j, root['layer'], 'nodes', result['visited'], flush=True)
    row = next(row for row in data if row['j'] == 16 and row['v'] == 28223)
    for excess, expected in [(8, (81, 3)), (12, (6561, 559))]:
        result = parse(row['j'], row['v'], row['root'], excess,
                       node_cap=4000000, initial_depth=4)
        require(result['complete'], 'coupled fractional search exhausted')
        require(not result['finite_certificates'] and
                all(c['tmin'] == 0 for c in result['certificates']),
                'no unresolved finite exceptions in coupled test')
        require((result['coverage_modulus'], result['covered']) == expected,
                'exact coupled guard coverage')
        require(not result['actual_covered'], 'original source z=0 stays uncovered')
        require(all(c['odd_excess'] <= excess for c in result['certificates']),
                'all certificates obey odd-excess budget')
        if excess == 8:
            require(result['minimal_guards'] == [(12, 27)], 'first fractional guard')
        print('coupled negative complement:', excess, expected,
              'nodes', result['visited'], flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    bind(checker)
    incoming = verify_incoming()
    require(incoming == {'bound': 1024, 'states': 342, 'targets': 194},
            'incoming enumeration against direct-state oracle')
    reserves = reserve_actual()
    require(len(reserves) == 132 and sum(r['checks'] for r in reserves) == 213859,
            'actual reserve finite scope')
    check_oracles()
    check_witnesses()
    check_ladders()
    check_excursion_fibers()
    require(excursion_checks() == {'checks': 2820, 'widened': 219, 'modular_classes': 16},
            'full excursion finite scope')
    records = record_checks()
    require(records['resets'] == 4 and records['charges'] == [5, 1, 7, 0],
            'labelled record and occupation check scope')
    native_cycle_energies()
    if not args.quick:
        check_corner_searches()
    print('Scope:', 'quick oracles and witnesses' if args.quick else 'full finite searches',
          '; global production and positive residual energy remain open.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
