"""Exact sources and exhaustive half-cell exclusions for L2113."""

from fractions import Fraction as F
from itertools import combinations
import json
from math import gcd, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def odd_step(x, d, multiplier=3):
    value = multiplier*x+d
    if value == 0:
        raise ValueError('Zero has no odd successor')
    exponent = 0
    while value % 2 == 0:
        exponent += 1
        value //= 2
    return value, exponent


def rho(word):
    prefix, numerator = 0, 0
    for exponent in word:
        numerator = 3*numerator + 2**prefix
        prefix += exponent
    return numerator


def coordinates(values, word, d):
    t = len(word)//2
    a = sum(word)//2
    heights, sums, differences = [], [], []
    for i, x in enumerate(values):
        h = sum((word+word)[i:i+t])-a
        y = values[(i+t) % (2*t)]
        left, right = 2**max(-h, 0)*x, 2**max(h, 0)*y
        heights.append(h)
        sums.append(F(left+right, d))
        differences.append(F(left-right, d))
    return heights, sums, differences


def verify_source(row):
    d, t, a = (row[key] for key in ('d', 't', 'a'))
    values, word = row['values'], row['exponents']
    need(len(values) == len(word) == 2*t, 'exact source length')
    need(len(set(values)) == 2*t, 'primitive source: all values distinct')
    need(sum(word) == 2*a and a < 2*t, 'even totals and slope below two')
    need(all(x % 2 == 1 and x > 5*d for x in values), 'ordinary source above 5d')
    need(all(gcd(x, d) == 1 for x in values), 'forcing is not a common scale')
    for i, x in enumerate(values):
        need(odd_step(x, d) == (values[(i+1) % (2*t)], word[i]),
             'literal source step and exact valuation')
        need((2**word[i]*values[(i+1) % (2*t)]-d)//3 == x,
             'source inverse equality')

    D, M = 2**a-3**t, 2**a+3**t
    need(D > 0 and D % d == 0 and gcd(d, M) == 1, 'split conductors')
    need(d*rho(word) == values[0]*D*M, 'full ordinary closing equation')
    need(rho(word) % M == 0, 'unit-forcing antiperiodic conductor')
    h, sums, differences = coordinates(values, word, d)
    need(len(set(map(abs, h))) > 1 and max(map(abs, h)) == 6,
         'nonconstant absolute heights bounded by six')
    need(all(u.denominator == 1 for u in differences), 'every unit U ordinary')
    need(all(s.denominator == d for s in sums), 'every unit S has denominator d')
    alpha, beta = [], []
    for i in range(2*t):
        j = (i+1) % (2*t)
        exponent = word[i]+min(h[j], 0)-min(h[i], 0)
        other = exponent+abs(h[j])-abs(h[i])
        alpha.append(exponent)
        beta.append(other)
        need(exponent > 0 and other > 0, 'positive normalized words')
        sign = (h[i] > 0)-(h[i] < 0)
        need(2**exponent*sums[j] == 3*sums[i]+1+2**abs(h[i]), 'unit S equation')
        need(2**exponent*differences[j] == 3*differences[i]-sign*(2**abs(h[i])-1),
             'unit U equation')
        need(sums[(i+t) % (2*t)] == sums[i], 'S half-periodic')
        need(differences[(i+t) % (2*t)] == -differences[i], 'U antiperiodic')
    need(sum(alpha[:t]) == sum(beta[:t]) == a, 'normalized half totals')
    need(alpha[:t] == alpha[t:] and beta[:t] == beta[t:], 'normalized half words')

    if d == 125:
        need(min(values) > 7*d and gcd(2*t, 2*a) == 2, 'first source size and primitive slope')
        switches = [i for i in range(2*t)
                    if differences[i]*differences[(i+1) % (2*t)] < 0]
        need(switches == [35, 72], 'one sign-change seed in each half')
        for i in switches:
            j = (i+1) % (2*t)
            need(abs(differences[i]) == abs(differences[j]) == 1 and h[i] == h[j],
                 'small seed endpoints at fixed signed height')
            need(abs(h[i]) == 3, 'small seed height three')
        need(values[35] == 8*values[72]+d, 'literal unit seed pair')
    elif d == 251:
        need(all(d % j for j in range(2, isqrt(d)+1)), 'second forcing prime')
    else:
        raise ValueError('Unexpected source input')
    print(f'd={d}: primitive ({2*t},{2*a}); U ordinary, every S denominator {d}')


def exclude_half_cell(row):
    d, t, a, bound = (row[key] for key in ('d', 't', 'a', 'B'))
    need((3*bound+d)**t < 2**a*bound**t, 'exact universal target-minimum bound')
    returns, tested = [], 0
    for start in range(1, bound, 2):
        x, total = start, 0
        for _ in range(t):
            x, exponent = odd_step(x, d)
            total += exponent
        tested += 1
        if x == start:
            returns.append([start, total])
        need(x != start or total != a, 'candidate start is not a half-cell target')
    need(returns == row['expected_target_returns'], 'complete return list')
    need(tested == bound//2, 'all odd starts strictly below bound tested')
    print(f'd={d}: all {tested} target starts excluded; returns {returns}')


def controls():
    for multiplier, d, values in (
        (3, -1, [5, 7]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (3, 1, [-1]),
        (3, 1, [-5, -7]),
        (3, 1, [-17, -25, -37, -55, -41, -61, -91]),
        (5, 1, [13, 33, 83]),
        (5, 1, [17, 43, 27]),
    ):
        for i, value in enumerate(values):
            need(odd_step(value, d, multiplier)[0] == values[(i+1) % len(values)],
                 'known sign or multiplier cycle accepted')

    # The forcing-59 source has actual integer differences but fails unit U.
    word = [1, 1, 1, 2, 1, 4]
    start = F(59*rho(word), 2**sum(word)-3**len(word))
    need(start.denominator == 1, 'forcing-59 ordinary start')
    x, values = int(start), []
    for exponent in word:
        values.append(x)
        x, actual = odd_step(x, 59)
        need(actual == exponent, 'forcing-59 exact step')
    need(x == start, 'forcing-59 closed')
    _, _, differences = coordinates(values, word, 59)
    need(all((59*u).denominator == 1 for u in differences), 'actual forcing-59 U ordinary')
    need(any(u.denominator != 1 for u in differences), 'unit forcing-59 U nonordinary')


def natural_selector_comparison():
    row = json.loads((Path(__file__).parent/'assets/natural47.json').read_text())
    d, t, a = (row[key] for key in ('d', 't', 'a'))
    values, word = row['values'], tuple(row['exponents'])
    need(len(values) == len(set(values)) == len(word) == 2*t, 'forcing-47 primitive length')
    need(sum(word) == 2*a, 'forcing-47 even exponent total')
    for i, x in enumerate(values):
        need(odd_step(x, d) == (values[(i+1) % (2*t)], word[i]), 'forcing-47 exact source')
    D, M = 2**a-3**t, 2**a+3**t
    need(D % d == 0 and gcd(d, M) == 1, 'forcing-47 conductors')
    g = D//d
    need(g == 209 and gcd(D, rho(word)) == g, 'forcing-47 target divisor')
    h, _, differences = coordinates(values, word, d)
    need(all(u.denominator == 1 for u in differences), 'forcing-47 unit U ordinary')
    natural = set()
    for i in range(2*t):
        alpha = tuple(word[(i+j) % (2*t)]
                      + min(h[(i+j+1) % (2*t)], 0)-min(h[(i+j) % (2*t)], 0)
                      for j in range(t))
        beta = tuple(alpha[j]+abs(h[(i+j+1) % (2*t)])-abs(h[(i+j) % (2*t)])
                     for j in range(t))
        start = (i+t) % (2*t) if h[i] >= 0 else i
        window = [word[(start+j) % (2*t)] for j in range(t)]
        window[-1] += abs(h[i])
        for candidate in (alpha, beta, tuple(window)):
            need(min(candidate) > 0 and sum(candidate) == a, 'natural positive target word')
            natural.add(min(candidate[j:]+candidate[:j] for j in range(t)))
    need(len(natural) == row['natural_cyclic_class_count'], 'eight natural cyclic classes')
    need(all(rho(v) % g for v in natural), 'no natural word has an integral target')
    targets, total_words = 0, 0
    for cuts in combinations(range(1, a), t-1):
        boundaries = (0, *cuts, a)
        candidate = tuple(boundaries[i+1]-boundaries[i] for i in range(t))
        total_words += 1
        numerator = rho(candidate)
        if numerator % g:
            continue
        targets += 1
        start = x = numerator//g
        for exponent in candidate:
            x, actual = odd_step(x, d)
            need(actual == exponent, 'fair comparison target exact valuation')
        need(x == start, 'fair comparison target closes')
    need(total_words == 1716 and targets == row['target_word_count'], 'complete fair target count')
    print(f'd=47: {targets} targets among {total_words} words; no natural class succeeds')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    rows = json.loads((Path(__file__).parent/'assets/controls.json').read_text())
    need([row['d'] for row in rows] == [125, 251], 'both retained inputs')
    for row in rows:
        verify_source(row)
        exclude_half_cell(row)
    controls()
    natural_selector_comparison()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
