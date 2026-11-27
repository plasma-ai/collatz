"""Exact evidence for actual cyclic return decoders and their obstructions.

Full check: all retained paths and target words, five uniform return identities,
three translated libraries, the complete 2450-pair affine obstruction, and
complete positive centered-coefficient absence on four rational sources.
The largest absence check traverses about 25 million even progression points.
Expected runtime: a few minutes, single thread; Python integer/Fraction only.
--quick omits the four complete centered absence checks and explicitly does
not verify L8682. No finite sample is a proof of a uniform supplier.
"""

import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
from time import perf_counter

from tools import Checker, evidence_parser
from util.arithmetic import (
    A_PATH, B_PATH, apply_word, b_source, centered_choices,
    check_same_forcing, core6, cycle, decode, numerator,
    padded, path_map, require, source, targets, unit6,
)


ASSETS = Path(__file__).resolve().parent / 'assets'


def load(name):
    return json.loads((ASSETS / (name+'.json')).read_text())


def decoder_arithmetic():
    for k in range(1, 8):
        for total in range(k, 13):
            for word, n in targets(k, total):
                require(decode(n, k, total) == word, 'greedy inverse')
                require(3**k-2**k <= n <=
                        3**(k-1)+2**(total-k+1)*(3**(k-1)-2**(k-1)),
                        'extremal numerator bounds')
    require(path_map(A_PATH) == (3, 7, 25), 'three-edge return')
    require(path_map(B_PATH) == (4, 8, 83), 'four-edge return')


def affine_word(alpha, shift, row):
    length, total, c = row
    d = 2**total-3**length
    n = alpha*(c+d)-shift*d
    if n.denominator != 1:
        return None
    return decode(n.numerator, length, total)


def identity(alpha, shift, row, word):
    length, total, c = row
    require(len(word) == length and sum(word) == total, 'target lengths')
    for x in map(F, (0, 1)):
        require(apply_word(alpha*(x+1)-shift, word) ==
                alpha*((3**length*x+c)/2**total+1)-shift,
                'affine map identity')


def stabilized(row, alpha):
    length, total, c = row
    t = alpha*(c+2**total-3**length)-2**total
    if not t or t.denominator & (t.denominator-1):
        return None
    n, d = abs(t.numerator), t.denominator
    valuation = (n & -n).bit_length()-(d & -d).bit_length()
    cutoff = max(0, 1-valuation)
    for a in range(cutoff+1):
        word = affine_word(alpha, F(1), padded(row, a))
        if word is not None:
            return a, word
    return None


def return_library():
    rows = load('return_library')
    require(len(rows) == 37, 'retained path domain')
    accepted = []
    unpadded = 0
    for r in rows:
        triple = path_map(r['path'])
        require(triple == (r['length'], r['total'], r['numerator']),
                'retained path numerator recomputed')
        require(len(r['path']) <= 6 and sum(e[3] for e in r['path']) <= 16
                and all(1 <= e[0] <= 6 and abs(e[1]) <= 127 for e in r['path']),
                'finite return domain')
        require(len({tuple(e[:2]) for e in r['path']}) == len(r['path']),
                'simple first-return state path')
        length, total, c = triple
        d = 2**total-3**length
        choices = [F(n+d, c+d) for _, n in targets(length, total)
                   if F(n+d, c+d) > 0 and core6(F(n+d, c+d).denominator) == 1]
        unpadded += bool(choices)
        found = stabilized(triple, F(59, 24))
        require((found is None) == (r['word'] is None), 'padding classification')
        if found is not None:
            require(found == (3, r['word']) and r['word'][0] == 2,
                    'common three-padding word')
            identity(F(59, 24), F(1), padded(triple, 3), r['word'])
            accepted.append(r)
    require(unpadded == 9 and len(accepted) == 5, 'finite library counts')
    require(len({tuple(tuple(e) for e in r['path']) for r in rows}) == 37,
            'distinct retained return paths')
    require(affine_word(F(11, 9), F(1), (3, 7, 25)) == [2, 3, 2],
            'all-padding A fold')
    identity(F(11, 9), F(1), (3, 7, 25), [2, 3, 2])
    # Check joins for every accepted return and both kinds of next boundary.
    for r in accepted:
        triple = (r['length'], r['total'], r['numerator'])
        for a in range(2, 10):
            for next_division in (0, 1):
                word = list(r['word'][1:]) if a == 2 else [1]*(a-3)+r['word']
                word[-1] += next_division
                length, total, c = padded(triple, a)
                for x in map(F, (0, 1)):
                    y = (F(59, 24)*(x+1)-1)/2**(a == 2)
                    nxt = (3**length*x+c)/2**total
                    require(apply_word(y, word) ==
                            (F(59, 24)*(nxt+1)-1)/2**next_division,
                            'division absorbed across actual boundary')
    # Every ordered triple of the five returns, including mixed paths.
    for indices in product(range(5), repeat=3):
        selected = [accepted[i] for i in indices]
        pads = (2, 3, 3)
        spec = [(r['path'], a) for r, a in zip(selected, pads)]
        k = sum(r['length']+a for r, a in zip(selected, pads))
        total = sum(r['total']+a for r, a in zip(selected, pads))
        if 2**total <= 3**k:
            continue
        src = source(spec)
        words = []
        for j, (r, a) in enumerate(zip(selected, pads)):
            word = list(r['word'][1:]) if a == 2 else [1]*(a-3)+r['word']
            word[-1] += pads[(j+1) % 3] == 2
            words.extend(word)
        ys = check_same_forcing(src, words)
        require(len(words) == k and sum(words) == total and
                ys[0] == (F(59, 24)*(src['anchors'][0]+1)-1)/2,
                'closed common-library fold')


def twisted_examples():
    for r, k in [(3, 20), (7, 47), (11, 75), (37, 253)]:
        n = k-3*r
        pads = [(j+1)*n//r-j*n//r for j in range(r)]
        src = source([(A_PATH, a) for a in pads])
        require(min(src['values']) >= F(713*r, 93312), 'family minimum bound')
        target = [e for a in pads for e in [1]*a+[2, 3, 2]]
        ys = check_same_forcing(src, target)
        require(ys[0] == (11*src['values'][0]+2)/9 and len(target) == k,
                'A fold on same source')
        if (r, k) == (7, 47):
            require(src['g'] == 2 and src['primitive'] and
                    min(src['values']) ==
                    F(158660406498704493967595, 11190117503999658421781),
                    'primitive large-minimum twisted witness')
    src = b_source((2, 2, 3, 3, 3))
    require(src['primitive'] and src['g'] == 2 and min(src['values']) ==
            F(26851959427269139, 3448138688185469), 'critical tau-three witness')


CHARTS = [
    (F(65, 27), F(7, 9), (1, 2, 3)),
    (F(278, 81), F(109, 27), (0, 1, 2, 3)),
    (F(155, 81), F(43, 27), (0, 1, 2, 4)),
]


def affine_libraries():
    rows = []
    for w0, n0 in targets(4, 8):
        for w1, n1 in targets(5, 9):
            a = n1-2*n0
            b = 3*n0-n1
            shift = F(a, 81)
            alpha = F(81*b+256*a, 81*258)
            if alpha <= 0 or core6(alpha.denominator) != 1:
                continue
            words = [decode(a*3**p+b*2**p, p+4, p+8) for p in range(5)]
            require(words[0] == w0 and words[1] == w1, 'forced affine coefficients')
            require(not all(w is not None for w in words), 'five-padding obstruction')
            rows.append((alpha, shift))
    require(len(rows) == 42 and len(set(rows)) == 42, 'complete affine candidate count')
    for alpha, shift, alphabet in CHARTS:
        require(alpha*2-shift > 1 and (alpha*51-shift).denominator == 1,
                'positive nontrivial anchors and residue fifty integrality')
        for a in alphabet:
            row = padded((4, 8, 83), a)
            word = affine_word(alpha, shift, row)
            require(word is not None, 'chart covers stated alphabet')
            identity(alpha, shift, row, word)
        for pads in product(alphabet, repeat=3):
            k, total = sum(pads)+12, sum(pads)+24
            if 2**total <= 3**k:
                continue
            src = b_source(pads)
            target = [e for a in pads for e in affine_word(alpha, shift, padded((4, 8, 83), a))]
            ys = check_same_forcing(src, target)
            require(ys[0] == alpha*(src['values'][0]+1)-shift,
                    'same chart closes every concatenation')
    for a in range(4, 30):
        require(affine_word(F(65, 27), F(7, 9), padded((4, 8, 83), a)) is None,
                'translated-chart exclusion consistency')


def centered_obstructions():
    for pads in [(0, 4, 4), (0, 5, 3), (1, 4, 3), (1, 3, 3, 3, 3)]:
        src = b_source(pads)
        require(src['primitive'] and min(src['values']) >= 5, 'eligible centered witness')
        if len(pads) == 5:
            require(src['g'] == 2 and min(src['values']) ==
                    F(24697809990025747, 3448138688185469), 'gcd-two witness')
            reps = []
            at = 0
            for a in pads:
                j = at+a
                for i, sheet in [(at, 0), (j+1, 0), (j+1, 1), (j+2, 1)]:
                    x = src['oriented'][i]
                    t, z = src['edges'][i][:2]
                    reps.append(x if sheet == 0 else 2**t*x-z)
                at = j+4
            require(len(reps) == 20 and all(any(unit6((x+1)/(y+1)) for y in reps)
                    for x in src['values']), 'exact all-phase equivalence coverage')
        else:
            reps = src['values']
        largest = 0
        for x in reps:
            count, choices = centered_choices(x, src['k'], src['total'])
            largest = max(largest, count)
            require(not choices, 'complete positive centered absence')
        print('Complete centered absence:', pads, 'representatives', len(reps),
              'largest interval', largest, flush=True)


def translations_and_mixed_source():
    repairs = load('translated_targets')
    require(len(repairs) == 75, 'retained translation domain')
    for row in repairs:
        pads = row['padding']
        rot = row['rotation']
        src = b_source(pads[rot:]+pads[:rot])
        alpha, shift = F(row['alpha']), F(row['shift'])
        require(alpha > 0 and core6(alpha.denominator) == core6(shift.denominator) == 1,
                'localized translated coefficients')
        word = row['word']
        require(len(word) == src['k'] and sum(word) == src['total'], 'half target totals')
        ys = check_same_forcing(src, word)
        require(ys[0] == alpha*(src['values'][0]+1)-shift, 'whole-return translated repair')
    fixture = load('mixed_source')
    src = b_source(fixture['padding'])
    require(src['word'] == fixture['source']['word'] and src['primitive']
            and src['g'] == 2 and len(src['word']) == 122 and sum(src['word']) == 194
            and min(src['values']) == F(fixture['source']['minimum']) > 23,
            'mixed actual source and minimum')
    catalogue = {(F(r['alpha']), F(r['shift'])) for r in fixture['fixed_catalog']}
    require(len(catalogue) == 111, 'retained finite catalogue')
    d = 2**src['total']-3**src['k']
    for x in src['values']:
        for alpha, shift in catalogue:
            n = (alpha*(x+1)-shift)*d
            require(n.denominator != 1 or decode(n.numerator, src['k'], src['total']) is None,
                    'catalogue absence, not unrestricted affine absence')


def controls_and_transport():
    controls = [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),
                (3,5,19),(3,5,23),(3,5,187),(3,47,65),
                (3,59,133),(3,59,217),(3,13,131),(3,1,1)]
    for m, c, start in controls:
        values, word, x = [], [], start
        while x not in values:
            require(len(values) < 100, 'finite native control closes')
            values.append(x)
            n = m*x+c
            require(n > 0, 'positive native successor')
            e = (n & -n).bit_length()-1
            word.append(e)
            x = n//2**e
        require(x == start and cycle(word, m, c) == list(map(F, values)),
                'actual native cycle')
        k, total = len(word), sum(word)
        prefixes = [0]
        for e in word:
            prefixes.append(prefixes[-1]+e)
        def prefix(i):
            laps, j = divmod(i, k)
            return laps*total+prefixes[j]
        for s in range(1, k):
            for cp in range(-2, total+3):
                taus = [cp-prefix(i+s)+prefix(i) for i in range(k)]
                zs = [F(2)**t*values[i]-values[(i+s) % k] for i, t in enumerate(taus)]
                for i, (t, z) in enumerate(zip(taus, zs)):
                    nxt = zs[(i+1) % k]
                    require(m*z+c*(F(2)**t-1) == 2**word[(i+s) % k]*nxt,
                            'physical shifted row')
                    if z*nxt < 0:
                        n = abs(z)*F(2)**max(-t, 0)
                        require(n.denominator == 1 and n.numerator % 2 == 1
                                and m*n < abs(c)*(2**abs(t)-1), 'physical crossing threshold')
                for q in (-2, -1, 1, 2):
                    require(taus == [cp+q*total-prefix(i+s+q*k)+prefix(i) for i in range(k)],
                            'multi-lap identity')
        if m == 3 and k % 2 == 0:
            require(not any(values[(i+k//2) % k] == 2*values[i]+c for i in range(k)),
                    'native controls lack the required opposite anchor')
    def grouped(word):
        values = cycle(word)
        length, total = len(word), sum(word)
        g = gcd(length, total)
        k, e = length//g, total//g
        prefixes = [0]
        for a in word:
            prefixes.append(prefixes[-1]+a)
        forcing, averages = [F(0)]*k, [F(0)]*k
        for i, x in enumerate(values):
            j = i % k
            h = (i*e-k*prefixes[i]-(j*e % k))//k
            weight = F(2)**(-h)
            forcing[j] += weight
            averages[j] += weight*x
        return forcing, averages

    # Explicit averages of the same source rows, not independent affine data.
    fs = list(map(F, ['5/4','13/4','13/8','7/4','7/8']))
    ls = list(map(F, ['2135/52','3235/52','4937/104','3745/52','5663/104']))
    bs = [1,2,1,2,2]
    require(grouped([1,1,1,1,1,2,1,2,1,2,5,1,1,1,3]) == (fs, ls),
            'actual denominator-thirteen grouped values')
    require(all(3*ls[i]+fs[i] == 2**bs[i]*ls[(i+1) % 5] for i in range(5)),
            'literal averaged rows')
    require(2*fs[0]-fs[1] == F(-3,4) and fs[0] == F(5,4),
            'false average forcing factorization')
    xs = cycle([1]*4+[2]*6)
    require(xs[0].denominator == 499, 'nonintegral source control')
    word = [1]*4+[2]*6
    sums = [0]
    for e in word*2:
        sums.append(sums[-1]+e)
    require([8-sums[i+5]+sums[i] for i in range(10)] ==
            [2,1,0,-1,-2,-2,-1,0,1,2], 'balanced-word unit exclusion')
    fs = list(map(F, ['5/4','3/2','1','3/2','5/4']))
    ls = list(map(F, ['125/4','95/2','36','109/2','165/4']))
    require(grouped([1]*4+[2]*6) == (fs, ls), 'actual denominator-499 grouped values')
    require(all(3*ls[i]+fs[i] == 2**bs[i]*ls[(i+1) % 5] for i in range(5)),
            'dyadic average control')
    x, total = 27, 0
    for _ in range(16):
        n = 3*x+1
        e = (n & -n).bit_length()-1
        total += e
        x = n//2**e
    require((x, total, 2**total*(27-x)) == (593,21,-1186988032), 'nonclosed transient boundary')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    start = perf_counter()
    checks = [decoder_arithmetic, return_library, twisted_examples,
              affine_libraries, translations_and_mixed_source, controls_and_transport]
    if args.quick:
        print('REDUCED COVERAGE: centered absence (L8682) omitted.', flush=True)
    else:
        checks.append(centered_obstructions)
    for check in checks:
        print('CHECK:', check.__name__, flush=True)
        check()
        checker.check(check.__name__, True)
    print(f'Elapsed: {perf_counter()-start:.1f} seconds.', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
