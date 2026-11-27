"""Exact finite obligations; logarithms are diagnostics, not sign certificates."""

import json
from fractions import Fraction
from itertools import product
from pathlib import Path

from algebra import H, C, K, family, rational_cycle
from auxiliary import small, replay_zero_left
from core import require, step
from fuels import all_small, check_union, measures
from interface import direct_tests, modular_tests
from live import case as live_case
from next_returns import complete_tail, exact_returns
from packets import packet
from terminal import case as terminal_case
from util.order_grammar import edges


def exact_row(s, a, b, t):
    d, L, p, q = s
    dd, LL, pp, qq = t
    U = -17 * L + H[p] * 2**d - H[q]
    V = -17 * LL + H[pp] * 2**dd - H[qq]
    kl, kr = K.get((p, a), 0), K.get((q, b), 0)
    require(2**b * V == 3 * U + kl * 2**d - kr, 'shifted carry identity')
    require(2*a+C[pp]-C[p]-3 == {(0, 2): 2, (1, 2): 1}.get((p, a), 0), 'left phase identity')
    require(2*b+C[qq]-C[q]-3 == {(0, 2): 2, (1, 2): 1}.get((q, b), 0), 'right phase identity')
    if L < 0:
        require(U > 0 and U % 2 == 0 and V > 0 and V % 3 == 0, 'ordinary shifted carry')


def fuels():
    require(81**3 > 2 * 64**3 and 81**8 < 64**8 * 2**3, '1/18 < lambda < 1/16')
    for p, choices in {0: (1, 2), 1: (1, 2), 2: (2,), 3: (2,)}.items():
        for a in choices:
            pp = {0: {1: 1, 2: 3}, 1: {1: 2, 2: 3}, 2: {2: 3}, 3: {2: 0}}[p][a]
            require(2**a * H[pp] - 3*H[p] + 17 == K.get((p, a), 0), 'phase table')
    ordinary = (417, 3337)
    s = (3, 1, 0, 3)
    for a, b in zip((2, 2, 1, 2, 2, 1, 1), (2, 1, 1, 2, 2, 2, 2)):
        ts = [t for aa, bb, t in step(s) if (a, b) == (aa, bb)]
        require(len(ts) == 1, 'native ordinary witness row')
        X, Y = ordinary
        for Z, e in ((X, a), (Y, b)):
            require((3*Z+1) % 2**e == 0 and ((3*Z+1)//2**e) % 2 == 1, 'exact native exponent')
        ordinary = ((3*X+1)//2**a, (3*Y+1)//2**b)
        exact_row(s, a, b, ts[0])
        s = ts[0]
        require(ordinary[1] == 2**s[0]*ordinary[0]+s[1], 'same ordinary pair')
    require(s == (2, -13, 2, 0) and ordinary == (449, 1783), 'low-debt endpoint')
    z = measures(s)
    require((z['U'], z['u'], z['S']) == (720, 2, 80), 'low-debt fuel')
    require(16**3 < 2*13**3 and 80 > 64, 'exact negative fuel sign')
    for expected in ((3, -21, 3, 1), (4, -35, 0, 2)):
        opts = list(step(s))
        require(len(opts) == 1 and opts[0][2] == expected, 'complete low-debt tail')
        s = expected
    require(not list(step(s)), 'tail forbidden')
    for r in family():
        s, t = r['s'], r['t']
        exact_row(s, r['a'], r['b'], t)
        x, y = measures(s), measures(t)
        require(x['u'] == 1 and y['u'] == 4 and y['S'] == 2**s[0], 'dyadic refill paid by ternary-free part')
    for m in range(1, 13):
        r = terminal_case(m)
        require(measures(r['after'])['f'] == 2 and not list(step(r['after'])), 'terminal-loss qualification')
    return 'ordinary counterexample, 21 dyadic and 12 terminal families'


def low_faces():
    out = []
    for e in (1, 2, 3):
        count = largest = total = 0
        for M in range(4**e+1, 3*4**e+2**(e-1), 2):
            for p, q in product(range(4), repeat=2):
                seen = {(e, -M, p, q)}
                todo = list(seen)
                while todo:
                    s = todo.pop()
                    for t, a, b in edges(s, reverse=True):
                        require(t[1] < 0, 'no nonnegative predecessor at a low face')
                        if t not in seen:
                            seen.add(t)
                            todo.append(t)
                    require(len(seen) < 10000, 'incomplete low-face component')
                count += 1
                largest = max(largest, len(seen))
                total += len(seen)
        out.append((count, largest, total))
    require(out == [(64, 12, 119), (272, 37, 715), (1056, 61, 3515)], 'full low-face domain')
    return str(out)


def census():
    result = check_union(all_small())
    require((result['states'], result['edges']) == (75381, 51285), 'complete small seed union')
    require(result['failed_exact'] == [(2, -13, 2, 0)], 'sole stronger-predicate exception')
    seeds = json.loads((Path(__file__).resolve().parents[1] / 'assets/adverse_seeds.json').read_text())
    require(len(seeds) == 26 and sorted(s[0] for s in seeds) == list(range(19, 45)), 'adverse seed domain')
    for d, L, p, q in seeds:
        require(0 < 3*L+1 < 2**d and L % 2 == 1 and p in range(4) and q in range(4), 'actual crossing seed')
    larger = check_union(tuple(s) for s in seeds)
    require((larger['states'], larger['edges']) == (217119, 217071), 'complete adverse components')
    require(not larger['failed_exact'], 'adverse exact predicate')
    X, Y = 4772441958067558273, 10746583912000187867124963495317257
    s = (51, Y-2**51*X, 3, 3)
    rows = 0
    while True:
        require(measures(s)['exact'], 'original failed-restart fuel')
        a = ((3*X+1) & -(3*X+1)).bit_length()-1
        b = ((3*Y+1) & -(3*Y+1)).bit_length()-1
        opts = [t for aa, bb, t in step(s) if (a, b) == (aa, bb)]
        if not opts:
            break
        require(len(opts) == 1, 'restart row unique')
        exact_row(s, a, b, opts[0])
        s = opts[0]
        X, Y = (3*X+1)//2**a, (3*Y+1)//2**b
        require(Y == 2**s[0]*X+s[1], 'restart original height')
        rows += 1
        require(rows < 100, 'restart did not complete')
    require(rows == 39 and s[1] == -109866875747054363, 'forty actual restart states')
    return 'small union, 26 retained adverse seeds and 40 restart states'


def packets():
    require(((3**16-1)//64) % 16 == 13 and (3**9-35)//64 == 307, 'packet binomial coefficients')
    for m in range(1024):
        R = ((pow(3, 16*m+9, 1024)-35) % 1024)//64
        require(R % 16 == (3+7*m) % 16, 'complete packet residue test')
    for m in range(128):
        live_case(m, lift=m < 12)
    closed = [z for m in range(128) if not (z := packet(m)).get('residual')]
    require(len(closed) == 120 and sum(z['states'] for z in closed) == 672, 'all-branch packet census')
    require(sorted(set((z['f'], z['states'], z['leaves'], z['depth']) for z in closed)) ==
            [(5, 5, 2, 3), (6, 5, 2, 3), (7, 8, 3, 4), (8, 8, 3, 4)], 'complete packet shapes')
    return '128 live families; 120 complete closed tails, 672 states'


def returns():
    require(((3**256-1)//1024) % 32 == 29 and ((3**185-35)//1024) % 32 == 9, 'residual binomial coefficients')
    for r in range(128):
        W = ((pow(3, 185+256*r, 32768)-35) % 32768)//1024
        require(W % 32 == (9+23*r) % 32, 'coupled residual unit')
    for r in (2, 6, 14, 3, 19):
        exact_returns(r)
    rows = [complete_tail(m) for m in (*range(11, 128, 16), 235, 315)]
    require([z['states'] for z in rows] == [12, 59, 18, 27, 12, 27, 18, 18, 27, 59], 'complete selected residual tails')
    return 'five exact returns and ten complete residual tails with ordinary lifts'


def auxiliary():
    pure = [tuple((H[q], q) for q in range(4))]
    tiny, sample = small(143), small(6001)
    require(tiny['cycles'] == pure and sample['cycles'] == pure, 'only pure auxiliary cycle in complete finite paths')
    require((tiny['starts'], tiny['max_length']) == (288, 6), 'small auxiliary domain')
    require((sample['starts'], sample['max_length']) == (12004, 11), 'large auxiliary domain')
    require(replay_zero_left()['rows'] == 4878, 'ordinary auxiliary conjugacy')
    r = 2*pow(3, -1, 17) % 17
    require(r == 12 and pow(r, 8, 17) == 16 and pow(r, 16, 17) == 1, 'exact defect modulus')
    for delta, blocks in ((16, 28), (32, 56)):
        K0, A = 4*blocks-delta, 6*blocks-delta
        require(3**(K0-4) < 2**(A-6) and 3**K0 > 2**A, 'minimal auxiliary counts')
        require(17992**K0 > 2**A*6003**K0 and 17992**4 > 64*6003**4, 'all-length auxiliary defect exclusion')
    require(3**(4*82-48) < 2**(6*82-48), 'remaining block lower bound')
    return 'complete native paths through 6001 and all-length defects 16,32'


def interface():
    require(((3**32-1)//128) % 64 == 61 and (-15*pow(17, -1, 64)) % 64 == 33,
            'modulo-64 doubling and forcing constants')
    require(61*33 % 64 == 29, 'normalized shadow coefficient modulo64')
    rows = modular_tests()
    require(len(rows) == 256 and sum(r['prefix_viable'] for r in rows) == 128, 'half-class modular split')
    lifts = direct_tests()
    require(len(lifts) == 16 and sum(r['left_valid'] and r['right_valid'] for r in lifts) == 2, 'ordinary interface lifts')
    return '256 parameter tests, 16 ordinary lifts with both original cuts'


def antipodes():
    word, xs = rational_cycle((0, 0, 0, 0, 0, 0, 0, 2, 2, 2))
    require(len(word) == 26 and sum(word) == 46 and len(set(xs)) == 26, 'primitive rational paired witness')
    for i, (x, exponent) in enumerate(zip(xs, word)):
        require(x > 0 and x.numerator % 2 == x.denominator % 2 == 1, 'positive odd rational native point')
        require((3*x+1)/2**exponent == xs[(i+1) % 26], 'literal rational native row')
    i, k, a = 16, 13, 23
    f = sum(word[(i+j) % 26] for j in range(k))-a
    X, Y = xs[i], xs[(i+k) % 26]
    require(f == -1 and X > Y, 'strictly increasing antipodal error')
    require(X == Fraction(7221054118237, 1937910809981) and
            Y == Fraction(6550881846653, 1937910809981), 'retained exact antipodes')
    full = Fraction(2**46, 3**26)
    for i in range(26):
        half = Fraction(1)
        for j in range(k):
            x = xs[(i+j) % 26]
            half *= 1 + 1/(3*x)
        f = sum(word[(i+j) % 26] for j in range(k))-a
        ratio = Fraction(2)**f * xs[(i+k) % 26]/xs[i]
        require(ratio**2 == half**2/full, 'exact exponential form of balanced forcing identity')
    return 'exact rational counterexample and 26 balanced forcing identities'
