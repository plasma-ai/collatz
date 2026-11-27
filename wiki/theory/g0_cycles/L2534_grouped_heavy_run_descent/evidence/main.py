"""Exact evidence for grouped heavy-run descent; normally a few seconds.

The parameter grid supplements the all-parameter proof. The retained words
test actual valuations, the full closing seam, conductors and primitive rank.
"""

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

from tools import Checker

CHECKER = Checker(quiet=True)
H = (F(299, 288), F(-301, 288))


def need(value, label):
    if not CHECKER.check(label, bool(value)):
        raise ArithmeticError(label)


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


def phase_lines(word, initial=(F(1), F(0)), multiplier=3, offset=1):
    values = []
    for exponent in word:
        values.append(initial)
        initial = compose((F(multiplier, 2**exponent), F(offset, 2**exponent)), initial)
    return values, initial


def affine(word):
    return phase_lines(word)[1]


def source_block(run):
    return (1, 1) + (2, 1) * (run - 1) + (3,)


def target_block(run, tail):
    prefix = (1, 1, 2) + (2, 1) * (run - 3)
    if tail == 0:
        return prefix + (1, 2, 2, 2)
    return prefix + (1, 2, 2, 1, 2) + (1, 2, 2) * (tail - 1) + (1, 3)


def period(word):
    return next(p for p in range(1, len(word) + 1)
                if len(word) % p == 0 and word == word[:p] * (len(word) // p))


def cycle(word, multiplier=3, offset=1):
    _, (slope, constant) = phase_lines(word, multiplier=multiplier, offset=offset)
    x = start = constant / (1 - slope)
    values = []
    for exponent in word:
        values.append(x)
        z = multiplier * x + offset
        need(z != 0 and z.denominator % 2 == 1, 'nonzero odd-denominator edge')
        n = abs(z.numerator)
        need(n & -n == 2**exponent, 'exact literal valuation')
        x = z / 2**exponent
    need(x == start, 'full literal closing seam')
    return tuple(values)


def decode(start, length, total, multiplier, offset):
    x, word, used = start, [], 0
    for index in range(length):
        if x.denominator % 2 == 0 or x.numerator % 2 == 0:
            return None
        z = multiplier * x + offset
        if z == 0:
            return None
        n = abs(z.numerator)
        exponent = (n & -n).bit_length() - 1
        if exponent < 1:
            return None
        used += exponent
        if used + length - index - 1 > total:
            return None
        word.append(exponent)
        x = z / 2**exponent
    return tuple(word) if x == start and used == total else None


def dominated(line, envelope):
    points = [F(3)]
    for (a, b), (c, d) in combinations(envelope, 2):
        if a != c and (d - b) / (a - c) > 3:
            points.append((d - b) / (a - c))
    slope, constant = line
    largest = max(a for a, _ in envelope)
    if slope > largest:
        return False
    if slope == largest and constant > max(b for a, b in envelope if a == largest):
        return False
    return all(slope * x + constant <= max(a * x + b for a, b in envelope)
               for x in points)


def parse_runs(runs):
    start = next(i for i, r in enumerate(runs) if r >= 3)
    runs = runs[start:] + runs[:start]
    groups = []
    for r in runs:
        if r >= 3:
            groups.append([r, 0])
        else:
            need(r == 1, 'only eligible heavy tail')
            groups[-1][1] += 1
    return groups


def residue(x, p):
    need(x.denominator % p != 0, 'source integral at guarded prime')
    return x.numerator * pow(x.denominator, -1, p) % p


def main():
    g = (F(299, 162), F(-391, 162))
    f = affine(source_block(1))
    need(compose(affine((1, 3)), g) == H, 'final seam identity')
    need(compose(affine((1, 2, 2)), g) == compose(g, f), 'heavy-tail conjugacy')

    for run in range(3, 31):
        q = F(9, 8)**(run - 3)
        source_peak = (q * F(729, 256), q * F(2673, 256) - 7)
        t0 = compose((F(299, 324), F(-1147, 324)), source_peak)
        t1 = compose((F(897, 1024), F(-1213, 1024)), source_peak)
        for tail in range(16):
            source = source_block(run) + source_block(1) * tail
            target = target_block(run, tail)
            need((len(source), sum(source)) == (len(target), sum(target)), 'unit shape')
            sl, sf = phase_lines(source)
            tl, tf = phase_lines(target, H)
            need(tf == compose(H, sf), 'complete formal block identity')
            need(source_peak in sl and all(dominated(x, [source_peak]) for x in sl),
                 'source peak on the whole entry ray')
            envelope = [t0] if tail == 0 else [t0, t1]
            need(all(e in tl for e in envelope), 'claimed peaks actually attained')
            need(all(dominated(x, envelope) for x in tl), 'exact target envelope')
            need(all(a > 0 and 3*a + b > 0 for a, b in tl), 'positive full target')
            need(all(source_peak[0] >= a and
                     3*(source_peak[0]-a)+source_peak[1]-b > 0 for a, b in envelope),
                 'strict peak descent on the whole entry ray')

    fixtures = json.loads((Path(__file__).parent / 'assets' / 'sources.json').read_text())
    for item in fixtures:
        groups = parse_runs(item['runs'])
        source = sum((source_block(r) + source_block(1)*j for r, j in groups), ())
        target = sum((target_block(r, j) for r, j in groups), ())
        xs, ys = cycle(source), cycle(target)
        need(period(source) == len(source), 'original source primitive')
        need(min(xs) >= 3, 'source floor')
        need(ys[0] == H[0]*xs[0]+H[1], 'actual source-conditioned boundary')
        need(ys[0].denominator == xs[0].denominator // gcd(xs[0].denominator, 299),
             'exact full conductor transfer')
        need(min(ys) > 0 and max(ys) < max(xs), 'positive maximum descent')
        need((period(target), max(ys)) < (period(source), max(xs)), 'original primitive rank')
        if item.get('off_residue'):
            d = 2**sum(source)-3**len(source)
            need(d % 119 == 0, 'both collision primes in determinant')
            need(residue(xs[0], 7) != 1 and residue(xs[0], 17) != 14,
                 'both original dictionary residues missed')
        if 'gcd' in item:
            need(gcd(len(source), sum(source)) == item['gcd'], 'specified total gcd')
        print(item['name'], 'K,A', (len(source), sum(source)),
              'primitive target', period(target), 'strict descent', True)

    controls = (
        ('minus5', (1, 2), 3, -1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ('five13', (1, 1, 5), 5, 1),
        ('five17', (1, 3, 3), 5, 1),
        ('five1', (1, 4), 5, 1),
        ('negative1', (1,), 3, 1),
        ('negative5', (1, 2), 3, 1),
        ('negative17', (1, 1, 1, 2, 1, 1, 4), 3, 1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59),
    )
    for name, word, multiplier, offset in controls:
        xs = cycle(word, multiplier, offset)
        returns = []
        for x in xs:
            y = F(299*x-301*offset, 288)
            t = decode(y, len(word), sum(word), multiplier, offset)
            if t is not None:
                ys = cycle(t, multiplier, offset)
                need(ys[0] == y, 'control return independently reconstructed')
                returns.append((str(x), str(y), t))
        need(not returns, 'no same-cell return under the numerical control law')
        print('control', name, 'literal same-cell returns', returns)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
