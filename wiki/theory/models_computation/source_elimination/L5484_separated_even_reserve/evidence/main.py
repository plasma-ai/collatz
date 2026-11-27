"""Exact finite evidence for the separated-even original-reserve barrier.

Default: all sources through one million, with all-clock smaller-source
comparisons at each queried prefix. No external data or cached successes.
"""

from collections import Counter
from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(x, multiplier=3, constant=1):
    return (multiplier*x+constant)//2 if x % 2 else x//2


def orbit(x, length, multiplier=3, constant=1):
    word = ''
    values = [x]
    for _ in range(length):
        word += 'O' if x % 2 else 'E'
        x = step(x, multiplier, constant)
        values.append(x)
    return word, values


def broader_grammar_counterexample():
    w = 'OOEOOEOOEOOEOEOOEOEOOEOOEOOEOOEOOOEO'
    u = 'OOOOOOOOOOOEOOOEOOEOEOOEEEOEEOOOEE'
    check((len(w), len(u), w.count('O'), u.count('O')) == (36, 34, 24, 23),
          'counterexample clocks and odd counts')
    check('EE' not in w and 'EOE' in w, 'broader grammar has the missing pattern')
    odds = 0
    for clock, ch in enumerate(w, 1):
        odds += ch == 'O'
        check(3**odds > 2**clock, 'every forward prefix strictly expands')
    for z in (0, 1, 2, 1000):
        n = 59087773691+2**36*z
        m, remainder = divmod(3*n+11, 4)
        check(remainder == 0 and 0 < m < n, 'actual smaller positive companion')
        nw, nx = orbit(n, 36)
        mw, mx = orbit(m, 34)
        check(nw == w and mw == u, 'complete literal parity guard')
        check(nx[-1] == mx[-1] == 242844289994+3**24*z, 'exact lifted meeting')
        inverse_value = nx[-1]
        for ch in w[::-1]:
            if ch == 'O':
                check(inverse_value % 3 == 2, 'greedy odd inverse legal')
                inverse_value = (2*inverse_value-1)//3
            else:
                check(inverse_value % 3 != 2, 'greedy even inverse forced')
                inverse_value *= 2
        check(inverse_value == n, 'greedy reference returns to the same original')
        check(F(2**34, 3**23)/F(2**36, 3**24) == F(3, 4), 'smaller inverse multiplier')
        check(F(m)-F(3, 4)*n == F(11, 4), 'positive affine carry retained')
        weight = F(4, (n+1)**2)
        occupation = Counter(nx[:-1])
        occupation.subtract(mx[:-1])
        boundary = Counter()
        for x, count in occupation.items():
            boundary[x] += weight*count
            boundary[step(x)] -= weight*count
        boundary = {x: value for x, value in boundary.items() if value}
        check(boundary == {n: weight, m: -weight}, 'same original-weight signed boundary')


def smaller_source_comparison(limit):
    atlas = {}
    queries = 0
    maximum_clock = 0
    maximum_source = 0
    for n in range(3, limit+1):
        odd_reserve = 0
        reduced = n
        while reduced % 3 == 0:
            odd_reserve += 1
            reduced //= 3
        value = n
        clock = odds = odd_run = 0
        query = bool(n % 2)
        store = True
        seen = set()
        while True:
            check(value not in seen and clock <= 10000, 'finite resolved source path')
            seen.add(value)
            previous = atlas.get(value)
            if query:
                queries += 1
                check(previous is None or previous[1] > odds+odd_reserve,
                      'no smaller ancestor within the original odd allowance')
                if clock > maximum_clock:
                    maximum_clock, maximum_source = clock, n
            if value <= 2 or (previous is not None and previous[1] <= odds):
                store = False
            if store:
                atlas[value] = (n, odds, clock)
            if not store and not query:
                break
            if value % 2:
                value = (3*value+1)//2
                odds += 1
                odd_run += 1
            else:
                if odd_run < 2:
                    query = False
                value //= 2
                odd_run = 0
            clock += 1
            if not store and not query:
                break
    print(f'All smaller sources through {limit}: {queries} queried prefixes; '
          f'longest prefix {maximum_clock} at {maximum_source}.')
    if limit == 1000000:
        check((queries, maximum_clock, maximum_source) == (2166857, 39, 763675),
              'declared default comparison window')


def controls():
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    for multiplier, constant, cycle in cycles:
        _, values = orbit(cycle[0], len(cycle), multiplier, constant)
        check(values == cycle+[cycle[0]], 'complete native control cycle')
        check(1 not in cycle, 'native cycle is not absorbed')
        mass = sum((F(1, (x+1)**2) for x in cycle), F(0))
        check(mass > 0, 'positive original control mass')
        check(Counter(cycle) == Counter(step(x, multiplier, constant) for x in cycle),
              'native signed cycle boundary is zero')
    for multiplier, constant, residue in ((3, 1, 2), (3, -1, 1), (5, 1, 3)):
        for target in range(1, 100):
            check(((2*target-constant) % multiplier == 0) ==
                  (target % multiplier == residue), 'literal native inverse guard')


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--limit', type=int, default=1000000)
    args = parser.parse_args()
    check(args.limit >= 3, 'nonempty finite comparison window')
    broader_grammar_counterexample()
    controls()
    smaller_source_comparison(args.limit)
    print('Four exact no-EE counterexample lifts, original signed boundaries, and four native cycles.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
