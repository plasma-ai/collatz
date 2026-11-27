"""Exact checks for guarded returns, original prices, and terminal boundaries.

From the repository root:
uv run --no-sync python wiki/research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence/main.py

Checks the complete first-paid census below 65536; retained literal merger
witnesses and their full affine guards; 64 native suffixes and deep block
calibrations; decreasing q=2,3 returns; the complete finite exceptional box
in the power-terminal proof; one-odd exponent families; and every incoming
word of length at most nine in the single-prefix obstruction reduction.
Uses exact standard-library arithmetic and tools.Checker. Expected runtime
below two minutes on one CPU, below 4 GiB. --quick uses the same domain.
No files are written. Assertions are not used, including under python -O.
Infinite claims require the retained proofs; neither census nor calibration
establishes complete original coverage or an infinite-orbit exclusion.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import evidence_parser
from util import all_block_returns, certificate_return, coverage, exit_partition
from util import mersenne_supplier, one_odd_head, power_terminal, progression_return, q3_return
from util.common import CHECK, affine, end, normalize, orbit, pword, require, step


def verify_clause(record):
    n, m, source, head = (record[key] for key in ('n', 'm', 'F', 'G'))
    require(0 < m < n and end(n, source) == end(m, head), 'literal paid native merger')
    a, c, d = affine(source)
    aa, cc, dd = affine(head)
    slope = Fraction(a * dd, aa * d)
    period = d * 3 ** max(0, head.count('O') - source.count('O'))
    increment = slope * period
    require(increment.denominator == 1 and int(increment) % dd == 0,
            'full affine lift preserves the incoming native guard')
    require(0 < slope < 1, 'full affine lift preserves strict original payment')
    for lift in (0, 1, 2, 10):
        nn, mm = n + period * lift, m + int(increment) * lift
        require(0 < mm < nn and end(nn, source) == end(mm, head),
                'native full-guard merger calibration')


def finite_coverage_and_witnesses(asset):
    census = coverage.run(65536)
    require(census['hard'] == 2903 and census['first_clock_zero'] == 1352,
            'complete finite domain including clock-zero originals')
    require(census['classes'] == {'W0': 557, 'W1': 1481, 'R': 718, 'A': 138, 'X': 9},
            'exact first-paid-clock classification, not eventual noncoverage')
    xs = [1819, 3175, 15519, 22687, 28519, 29935, 41919, 42855, 57391]
    require([row['n'] for row in census['X']] == xs,
            'all nine first-clock residuals retained')
    require(census['expanded_grammar_pass'] == 2903 and not census['nonexpanding'],
            'expanding incoming supplier finite calibration')
    require([row['n'] for row in census['missed_examples']] == [1567, 46015, 54399, 64287],
            'precise misses of the capped comparison algorithm')
    require([row['n'] for row in asset['first_clock_residuals']] == xs,
            'literal residual asset covers the declared finite domain')
    for row in asset['first_clock_residuals']:
        verify_clause(row)
        later = row['later_simple']
        require(0 < later['m'] < later['n'] and later['G'].count('E') <= 1,
                'later permitted incoming word remains paid')
        require(end(later['n'], later['F']) == end(later['m'], later['G']),
                'later closure does not depend on the first-clock classifier')
    for row in asset['capped_search_misses']:
        require(0 < row['m'] < row['n'] and end(row['n'], row['F']) == end(row['m'], row['G']),
                'complete native witness missed by bounded inverse search')
    require(end(7, 'O') == 11, 'explicit clock-zero hard original')


def prices_and_clocks(asset):
    for item in asset['price_repairs']:
        base, repair = item['base'], item['repair']
        built = progression_return.original(base['a'], base['r'], 2, base['branch'], 2)
        require(built == base, 'regenerated original price counterexample')
        require(base['helper'] > base['n'] and base['n'] % 9 == 0,
                'unpaid alternate supplier on actual multiple-of-nine original')
        verify_clause({'n': base['n'], **repair})
    require(asset['price_repairs'][0]['base']['n'] == 5877953775,
            'exact original witness for the first unpaid two-block supplier')
    n, h, m, terminal = 3175, 1127, 2543, 6113
    require(n - 2 ** (n.bit_length() - 1) == h and 0 < m < n,
            'genuine top-bit head and paid replacement')
    ns, ms = orbit(n), orbit(m)
    require(end(n, pword(ns, 26)) == end(m, pword(ms, 13)) == terminal,
            'exact unequal-clock replacement terminal')
    require(tuple(orbit(x).index(1) for x in (h, terminal, m)) == (88, 100, 113),
            'head-clock nonincrease counterexample')
    signature = lambda x: 2 * sum(v % 2 for v in orbit(x)[:orbit(x).index(1)]) - orbit(x).index(1)
    require((signature(159), signature(151)) == (0, -6),
            'coarse affine guard fails the required signature difference minus two')
    for row in asset['coarse_identity_failures']:
        n, m = row['n'], row['m']
        seed = next(item for item in asset['first_clock_residuals'] if item['n'] == row['seed_n'])
        a, c, d = affine(seed['F'])
        aa, cc, dd = affine(seed['G'])
        require(Fraction(row['alpha']) == Fraction(a * dd, aa * d)
                and Fraction(row['beta']) == Fraction(c * dd - cc * d, aa * d),
                'coarse supplier is the retained full-guard affine head')
        required = 2 * (seed['G'].count('O') - seed['F'].count('O')) - (len(seed['G']) - len(seed['F']))
        require(required == row['required_difference'], 'signature target from the actual slope ratio')
        require(Fraction(row['alpha']) * n + Fraction(row['beta']) == m and 0 < m < n,
                'coarse failure preserves the integral original-price supplier')
        require((signature(n), signature(m)) == (row['s_n'], row['s_m']),
                'literal finite convergence signatures for a coarse failure')
        require(signature(m) - signature(n) - row['required_difference'] == row['defect'] != 0,
                'nonzero fixed-affine-identity defect at the retained input')


def returns_and_boundaries():
    progression_return.main()
    exit_partition.main()
    all_block_returns.main()
    second, third = certificate_return.main(), q3_return.main()
    require((second['u_residue'], second['head_A'], second['head_C'], second['head_D'])
            == (110412735, 387420489, 1032585097, 536870912), 'exact q=2 decreasing guard')
    require((third['u_residue'], third['A'], third['C'], third['D'])
            == (2007019007, 3486784401, 8648101265, 4294967296), 'exact q=3 decreasing guard')
    pure = power_terminal.main()
    require([(r['a'], r['r'], r['branch'], r['b'], r['n']) for r in pure['cases']]
            == [(159, 3, 'EE', 7, 159), (239, 2, 'EE', 7, 239), (103, 1, 'EE', 7, 359)],
            'complete exceptional box in the infinite power-terminal reduction')
    for row in pure['cases']:
        n, m = row['n'], row['m']
        norm = normalize(m)
        word = progression_return.WORDS[row['a']] + norm['W'] + 'EO' * 3 + 'E'
        x = end(n, word)
        require(x < n or (x % 2 == 0 and x // 2 < n), 'all three exceptional terminals close')
    for a in (159, 239, 103):
        for r, branch in ((0, 'EE'), (1, 'EE'), (1, 'EO')):
            one_odd_head.construct(a, r, branch)
        one_odd_head.construct(a, 0, 'EE', 1)
    prefix = mersenne_supplier.main()
    require([(r['a'], r['b0']) for r in prefix] == [(159, 278), (239, 40), (103, 466)],
            'exact original exponent classes')
    require(prefix[0]['shortest_discovered'] is None and prefix[1]['shortest_discovered'] is None,
            'complete length-nine obstruction reduction has no paid prefix')
    require([r['word'] for r in prefix[2]['uniform']] == ['OOOE'],
            'uniform repaired class has its literal paid incoming word')
    for b in (466, 952, 1438):
        n = (1024 * 2 ** b - 1201) // 729
        supplier = (27 * n + 3) // 32
        require((27 * n + 3) % 32 == 0 and 0 < supplier < n,
                'original-priced Mersenne supplier calibration')
        require(end(supplier, 'OOOE' + 'O' * (b + 1)) == 3 ** (b + 1) - 1,
                'literal repaired family merger')


def controls():
    for coefficient, carry in ((3, -1), (5, 1)):
        for n in (5, 17):
            h = n - 2 ** (n.bit_length() - 1)
            require(set(orbit(n, coefficient, carry)).isdisjoint(orbit(h, coefficient, carry)),
                    'altered-map genuine top-bit controls remain disjoint')
        for n in (159, 239, 103, 27):
            require(step(n, coefficient, carry) % 2 == 0,
                    'required second odd letter fails on both controls')
    require(end(5, 'O', 5, 1) == 13, 'thirteen has a smaller incoming head for five-x-plus-one')


def main():
    evidence_parser(__doc__).parse_args()
    asset = json.loads((Path(__file__).parent / 'assets/paid_clauses.json').read_text())
    finite_coverage_and_witnesses(asset)
    prices_and_clocks(asset)
    returns_and_boundaries()
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
