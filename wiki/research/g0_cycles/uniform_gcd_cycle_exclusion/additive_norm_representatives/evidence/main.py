"""Check exact additive norm fixtures and the complete stated finite repairs.

Uses python-flint exact rational resultants, integer words and tools.Checker.
Recomputes the reducible and degree-41 identities, the repeated-selector
failure, the mod-7 correction, all eight retained ideal witnesses, all 35
remaining three-prefix residuals with domain coverage, and the three finite
divisor-product minima. Checks genuine signed/multiplier controls. Default
coverage is full; expected runtime is seconds to a few minutes. Run from
the repository root with uv run --no-sync python followed by this path.
These finite checks prove neither uniform selection nor L526. The universal
ideal and masking statements have separate elementary proofs.
"""

import json
from itertools import combinations
from math import gcd
from pathlib import Path

from flint import fmpq, fmpq_poly

from tools import evidence_parser
from util.arithmetic import (
    X,
    best_strip,
    check_residual,
    checker,
    data,
    divisors,
    dyadic,
    modulus,
    norm,
    odd_norm,
    oddpart,
    original_p,
    p_in_alpha,
    raised_word,
    require,
    run_words,
    strip,
    word_f,
)

ASSETS = Path(__file__).resolve().parent / 'assets'


def read(name):
    return json.loads((ASSETS / name).read_text())


def polynomial(values):
    return fmpq_poly([fmpq(v) for v in values])


def reducible_fixture():
    word = [1, 2, 2] * 2
    mod = X**6 - 2**10
    p = original_p(word)
    require(p == (X**2 + 2 * X + 8) * (X**3 + 32), 'word polynomial factors')
    g = (32 - X**3) / 64
    y = p + (X - 3) * g
    require(data(word) == (1357, 295), 'reducible full conductor')
    require(norm(p, mod) == 0, 'raw determinant vanishes')
    require(norm(y, mod) == -(2**26) * 59, 'corrected determinant exact')
    require(0 < oddpart(norm(y, mod).p) < 295, 'reducible certificate strict')


def degree_41_fixture():
    record = read('two_prefix.json')
    word = raised_word(41, 65, [12, 13])
    require(record['word'] == word, 'degree-41 exact word')
    mod = modulus(41)
    beta = 2 * X**24 - 3
    f = X**40 * (X - 1) * word_f(word) % mod
    require(f == 1 - X**39 + X**40 - X**15 + X**16, 'five-term identity')
    pi = X**3 - 1
    s = sum((X ** (3 * j) for j in range(8)), fmpq_poly([]))
    y = sum((-(X ** (3 * j)) + 2 * X ** (3 * j + 1) for j in range(5)), fmpq_poly([]))
    y += sum((X ** (16 + 3 * j) for j in range(8)), fmpq_poly([])) + X**39
    h = X**23 * (X - 1) * s / 2**62
    require(y == polynomial(record['y']), 'saved representative equals formula')
    require(h % mod == polynomial(record['h']), 'saved multiplier equals formula')
    require((pi * y - f) % mod == 0, 'exact dyadic division')
    require(2 * s * pi - beta == 1, 'explicit unit modulo beta')
    p = p_in_alpha(word)
    require((h * p - beta * y - y) % mod == 0, 'literal hP+beta g identity')
    require((X ** (65 * 12) / 2**19 - X) % mod == 0, 'alpha lies in original order')
    require((X**65 - beta - 3) % mod == 0, 'z equals alpha^65')
    delta = data(word)[1]
    require(delta == int(record['Delta']) == 420491770248316829, 'degree-41 conductor')
    require(norm(f, mod) == 570974888453669833, 'raw norm exact')
    require(norm(pi, mod) == 7, 'divisor norm exact')
    require(
        norm(y, mod) == fmpq(record['norm_y']) == 81567841207667119,
        'corrected norm exact',
    )
    require(0 < odd_norm(y, 41) < delta, 'degree-41 certificate strict')


def component_selector_failure():
    base = raised_word(29, 46, [12, 13])
    word = base * 2
    mod = X**58 - 2**92
    p = original_p(word)
    g = (2**46 - X**29) / 2**47
    y = p + (X - 3) * g
    require(norm(p, mod) == 0, 'repeated raw determinant vanishes')
    delta = data(word)[1]
    n = oddpart(norm(y, mod).p)
    require(delta == 241631459895276264674893207, 'repeat-selector conductor')
    require(n == 264320742197718287112467443 > delta, 'component selector fails size')


def mixture_fixture():
    record = read('mixture.json')
    word = [1, 1, 2, 2, 1, 2, 2, 2]
    require(record['word'] == word, 'mod-7 exact word')
    require(data(word) == (12377, 1631), 'mod-7 full conductor')
    mod = modulus(8)
    beta, pi = 2 * X**5 - 3, X**3 - 1
    y = fmpq_poly([2, 2, 2, fmpq(3, 2), fmpq(3, 2), fmpq(3, 2), fmpq(5, 4), fmpq(5, 4)])
    require(y == polynomial(record['y']), 'mod-7 witness matches formula')
    require((pi * y - word_f(word)) % mod == 0, 'mod-7 exact quotient')
    require((beta + 2 * X**5 * pi - 1) % mod == 0, 'mod-7 unit identity')
    require(
        (X**2 * p_in_alpha(word) / 2**10 + beta * y - y) % mod == 0,
        'mod-7 original-order identity',
    )
    require((X**65 / 2**8 - X) % mod == 0, 'mod-7 original-order alpha')
    require(norm(y, mod) == fmpq(record['norm_y']) == -fmpq(1, 1024), 'mod-7 norm')
    require(odd_norm(word_f(word), 8) == 7, 'mod-7 raw norm')


def temporal_runs():
    records = read('temporal_runs.json')
    require(
        [(r['start'], r['length']) for r in records] == [(9, 29), (9, 12), (8, 30)],
        'all three stress words retained',
    )
    candidates = divisors(41, 14)
    mod = modulus(41)
    u, beta = X**24 - 1, 2 * X**24 - 3
    require(2 * u - beta == 1, 'run multiplier is unit modulo beta')
    for record in records:
        s, length = record['start'], record['length']
        word = raised_word(41, 65, range(s, s + length))
        require(word == record['word'], 'stress word regenerated')
        rho, delta = data(word)
        require(
            delta == record['Delta'] and gcd(rho, delta) == record['G_diagnostic_only'],
            'stress arithmetic data',
        )
        f = X**40 * (X - 1) * word_f(word) % mod
        boosted = u * f % mod
        require(odd_norm(f, 41) == record['raw_norm'], 'stress raw norm')
        require(
            odd_norm(boosted, 41)
            == record['boosted_norm']
            == record['raw_norm'] * (2**24 - 1),
            'multiplier norm cost',
        )
        direct = best_strip(f, 41, delta, candidates)
        repaired = best_strip(boosted, 41, delta, candidates)
        require(
            direct == record['exhaustive_direct'][0] > delta, 'direct divisor minimum'
        )
        require(
            repaired == record['exhaustive_boosted'][0] == direct,
            'all finite divisor products fail multiplier repair',
        )
        check_residual(record)
        print(f'run ({s},{length}): exact divisor minimum {direct} > Delta', flush=True)


def three_prefixes():
    records = read('three_prefix.json')
    by_prefix = {tuple(r['prefixes']): r for r in records}
    require(len(by_prefix) == len(records) == 35, '35 unique retained prefix words')
    remaining = set()
    counts = [0, 0, 0]
    delta = 2**65 - 3**41
    candidates = divisors(41)
    for prefixes in combinations(range(1, 41), 3):
        word = raised_word(41, 65, prefixes)
        if word is None:
            continue
        counts[0] += 1
        f = word_f(word)
        n = odd_norm(f, 41)
        if n < delta:
            counts[1] += 1
            continue
        if strip(f, 41, delta, candidates) < delta:
            counts[2] += 1
            continue
        remaining.add(prefixes)
        require(prefixes in by_prefix, 'every remaining word has a retained witness')
        record = by_prefix[prefixes]
        require(
            record['word'] == word and record['raw_norm'] == n, 'prefix word and norm'
        )
        check_residual(record)
    require(remaining == set(by_prefix), 'complete remaining-prefix coverage')
    print(
        f'prefix coverage: admissible, raw pass, binomial repair = {counts}; 35 triples',
        flush=True,
    )


def ideal_witnesses():
    records = read('ideal_witnesses.json')
    keys = {(r['start'], r['length']) for r in records}
    require(len(keys) == len(records) == 8, 'eight unique ideal witnesses')
    expected = set()
    for s, length, word in run_words(41, 65):
        rho, delta = data(word)
        if gcd(rho, delta) > 1 and odd_norm(word_f(word), 41) >= delta:
            expected.add((s, length))
    require(keys == expected, 'complete G>1 raw-failing temporal-run coverage')
    mod = modulus(41)
    beta = 2 * X**24 - 3
    for record in records:
        s, length = record['start'], record['length']
        word = raised_word(41, 65, range(s, s + length))
        require(record['word'] == word, 'ideal word regenerated')
        rho, delta = data(word)
        require(gcd(rho, delta) == record['G'], 'ideal diagnostic gcd')
        y, g = polynomial(record['y']), polynomial(record['g'])
        require(dyadic(y) and dyadic(g), 'ideal witness uses only dyadic denominators')
        require(
            (record['h'] * p_in_alpha(word) + beta * g - y) % mod == 0,
            'ideal literal hP+beta g identity',
        )
        n = odd_norm(y, 41)
        require(n == record['norm_y'] and 0 < n < delta, 'ideal certificate exact norm')
        require((record['G'], n) in ((19, 57), (29, 16385)), 'reported ideal values')


def controls():
    cases = [
        ([1, 1, 1, 2, 1, 1, 4], 3, 1, -17, -139, 54905, 139),
        ([1, 1, 1, 2, 1, 1, 4], 3, -1, 17, -139, 54905, 139),
        ([1, 1, 5], 5, 1, 13, 3, 225, 225),
        ([1, 3, 3], 5, 1, 17, 3, 9, 9),
        ([1, 2], 3, 1, -5, -1, 1, 1),
    ]
    for word, multiplier, offset, start, delta, raw, final in cases:
        rho, actual_delta = data(word, multiplier, offset)
        require(
            actual_delta == delta and rho == start * delta, 'genuine integer control'
        )
        value = start
        for e in word:
            require(value % 2 == 1, 'control coordinate odd')
            t = multiplier * value + offset
            require(t % (1 << e) == 0, 'control step integral')
            value = t >> e
        require(value == start, 'control returns')
        k = len(word)
        f = offset * word_f(word)
        require(odd_norm(f, k) == raw, 'control raw norm')
        n = strip(f, k, delta, divisors(k, min(k, 8)), first=True, limit=10)
        require(n == final and n % abs(delta) == 0, 'control preserved by division')


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    reducible_fixture()
    degree_41_fixture()
    component_selector_failure()
    mixture_fixture()
    temporal_runs()
    three_prefixes()
    ideal_witnesses()
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
