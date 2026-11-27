"""Exact finite ingredients of L5483; no capped inverse search is a premise."""

from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(x, c=1):
    return (3*x+c)//2 if x % 2 else x//2


def orbit(x, c=1):
    seen = set()
    values = []
    while x not in seen:
        if len(values) >= 100:
            raise RuntimeError('finite ingredient not resolved')
        seen.add(x)
        values.append(x)
        x = step(x, c)
    return values, x


def paths_to(target):
    rows = []
    for m in range(1, 8):
        values, repeated = orbit(m)
        check(repeated in (1, 2), 'positive orbit fully resolved')
        if target in values:
            r = values.index(target)
            k = sum(x % 2 for x in values[:r])
            rows.append((m, r, k))
    return rows


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check(F(27, 13)**3 < 9 and 2**3 < 9, 'nonexceptional potential bounds')
    check(15**3 >= 7**3*9 and 5**3*9 >= 10**3, 'cycle potential dominates R')
    cycle = [5, 7, 10]
    check([step(x, -1) for x in cycle] == [7, 10, 5], 'negative control cycle')
    for e in range(3):
        for position in (1, 2):
            check(cycle[(position+e) % 3] != cycle[e], 'small-shadow wrong phase')
    for x in (11, 12):
        values, repeated = orbit(x, -1)
        check(repeated == 1 and 5 not in values, 'excluded U basin')
    for x, target_length, target_odds in ((14, 3, 1), (13, 6, 3)):
        values, _ = orbit(x, -1)
        r = values.index(5)
        check(r == target_length and sum(z % 2 for z in values[:r]) == target_odds,
              'allowed U entry time and odd count')
    positive = set()
    small = set()
    for m in range(1, 8):
        values, repeated = orbit(m)
        check(repeated in (1, 2), 'small positive orbit reaches the standard cycle')
        positive.update(values)
        if m <= 4:
            small.update(values)
    check(small == {1, 2, 3, 4, 5, 8}, 'anchor-zero finite orbit set')
    check(positive == {1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 13, 17, 20, 26},
          'anchor-three complete shortcut orbit set')
    check(max(positive) == 26, 'large cut excluded')
    check({z for z in positive if 9 <= z <= 19} == {10, 11, 13, 17},
          'complete list of coefficient-three cut values')
    check(paths_to(3) == [(3, 0, 0), (6, 1, 0)], 'coefficient-one candidates')
    check(paths_to(10) == [(7, 6, 4)] and F(3*2**6, 3**4) == F(64, 27) > 1,
          'first coefficient-three candidate fails contraction')
    check(paths_to(11) == [(7, 1, 1)] and F(3*2, 3) == 2 > 1,
          'second coefficient-three candidate fails contraction')
    check(orbit(7, -1)[0].index(5) == 2, 'remaining cycle candidate has wrong clock phase')
    print('Potential bounds, complete small basins, all cycle phases and both post-cut candidates')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
