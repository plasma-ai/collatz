"""Exact evidence for closed padding folds, their scoped limits, and norm factors.

Checks affine identities, same-source closure, the complete previous-label
classification, complete carry searches at the stated clocks, bounded chart
reachability, prime-power samples and exact foreign-factor witnesses. Python
integers/Fraction and python-flint; no scratch input, network or Lean. The
actual-return arithmetic is imported from the adjacent cyclic_return_decoders
owner by repository path. Expected runtime: under a few minutes, one thread.
--quick has the same coverage. Infinite statements additionally need the proofs.
"""

import json
import random
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
from time import perf_counter

import flint
from tools import Checker, evidence_parser
from util import carry, classification, clock, states
from util.shared import (
    P, arithmetic, comp, core6, cycle_from_word, decode, fold, identity,
    numerator, require, source, valuation, words,
)

ASSETS = Path(__file__).resolve().parent / 'assets'
WITNESSES = json.loads((ASSETS / 'witnesses.json').read_text())
G = (F(3230, 2187), F(419, 2187))
A = (F(6460, 2187), F(-377, 2187))
B = (F(6460, 2187), F(109, 2187))
CHARTS = [G, A, B]
TABLE = [
    (0, 0, 1, [1,2,1,3]), (0, 1, 2, [1,1,3,1,2]),
    (0, 2, 0, [1,1,1,1,5,1]), (0, 3, 0, [1,1,1,3,1,2,2]),
    (0, 4, 0, [1,1,1,2,1,3,1,2]),
    (1, 0, 1, [2,1,4,1]), (1, 1, 2, [2,3,1,1,2]),
    (1, 2, 0, [2,2,1,2,3,1]), (1, 3, 0, [2,2,2,1,1,2,2]),
    (2, 0, 1, [1,2,4,1]), (2, 1, 2, [1,4,1,1,2]),
    (2, 2, 0, [1,3,1,2,3,1]), (2, 3, 0, [1,3,2,1,1,2,2]),
]
GROUPED = {
    (3,): [1,1,4,1,1,1,2],
    (3,2): [1,1,3,1,1,1,2,4,2,1,1,1,2],
    (3,0,4): [1,1,1,1,2,1,2,1,4,5,1,1,1,2,2,1,1,1,2],
    (3,1,4): [1,1,2,2,3,1,2,1,2,3,1,1,1,1,1,4,1,1,1,2],
}


def uniform_data(pads):
    k, total, c = comp(*map(P, pads))
    d = 2**total-3**k
    j = sum(3**sum(a+4 for a in pads[i+1:])
            * 2**(sum(a+8 for a in pads[:i])+a) for i, a in enumerate(pads))
    require(c+d == 258*j, 'transported forcing sum')
    target = [e for a in pads for e in [1]*(a+3)+[5]]
    require(numerator(target) == 240*j-d, 'uniform target numerator')
    return k, total, c, d, j, target


def uniform_identities():
    h = F(40, 43), F(-3, 43)
    for a in range(101):
        identity(h, h, [a], [1]*(a+3)+[5])
    bases = list(words(4, 8))
    require(len(bases) == 35 and all((c+175) % 43 for c in bases), 'base-word 43 exception')
    for c in bases:
        alpha = F(c+175, 258)
        for a in range(11):
            identity((alpha, alpha-1), (alpha, alpha-1), [a], [1]*a+decode(c, 4, 8))
    require(pow(3, 27, 43) == 2 and all(pow(3, i, 43) != 1 for i in range(1, 42)),
            'order and discrete logarithm at 43')
    for n in range(1, 43):
        for total_pad in range(84):
            require(((pow(2, 8*n+total_pad, 43)-pow(3, 4*n+total_pad, 43)) % 43 == 0)
                    == ((total_pad-8*n) % 21 == 0), 'resonance congruence')
    for pads in ([0,4,1,4,2,4,3,4,3], [1,3,3,3,3], WITNESSES['resonant_padding']):
        k, total, c, d, j, target = uniform_data(pads)
        src = source(pads)
        require(src['primitive'] and min(src['values']) >= 5, 'actual eligible source')
        require(cycle_from_word(target)[0] == h[0]*src['anchors'][0]+h[1], 'same-source uniform chart')
        require((d % 43 == 0) == ((sum(pads)-8*len(pads)) % 21 == 0), 'source resonance')
        if len(pads) == 23:
            q = src['values'][0].denominator
            require((k, total) == (150, 242) and q == d//43
                    and valuation(d, 43) == valuation(c, 43) == 1 and j % 43,
                    'exact hard 43 branch')
            require(cycle_from_word(target)[0].denominator == d//5, 'uniform chart loses factor 43')


def state(a):
    return a+1 if a < 2 else 0


def three_state(pads):
    lookup = {(s, a): (t, w) for s, a, t, w in TABLE}
    target, cuts = [], []
    for i, a in enumerate(pads):
        s, t = state(pads[i-1]), state(a)
        require((s, a) in lookup and lookup[s, a][0] == t, 'covered cyclic state assignment')
        cuts.append((len(target), CHARTS[s]))
        target.extend(lookup[s, a][1])
    src = source(pads)
    ys = arithmetic.check_same_forcing(src, target)
    require(len(target) == src['k'] and sum(target) == src['total'], 'telescoped clocks')
    for x, (cut, (lam, mu)) in zip(src['anchors'], cuts):
        require(ys[cut] == lam*x+mu, 'actual cyclic boundary join')
    return src


def joined_folds():
    for s, a, t, word in TABLE:
        identity(CHARTS[s], CHARTS[t], [a], word)
        require(len(word) == a+4 and sum(word) == a+8+int(s != 0)-int(t != 0),
                'transition odd length and clock')
    require(all(5*l+m > 1 and core6(l.denominator) == core6(m.denominator) == 1
                for l, m in CHARTS), 'localized positive nontrivial charts')
    three_state(WITNESSES['resonant_padding'])
    tested = eligible = 0
    for n in (1, 3, 5, 7):
        for pads in product(range(5), repeat=n):
            if any(pads[i-1] in (0, 1) and a == 4 for i, a in enumerate(pads)):
                continue
            if pads != min(pads[i:]+pads[:i] for i in range(n)):
                continue
            k, total, _ = comp(*map(P, pads))
            if 2**total <= 3**k:
                continue
            src = three_state(pads)
            tested += 1
            eligible += src['primitive'] and min(src['values']) >= 5
    require((tested, eligible) == (5802, 502), 'complete short-necklace calibration')
    h = F(4031, 1536), F(911, 1536)
    for loop, word in GROUPED.items():
        identity(h, h, loop, word)
    loops = WITNESSES['grouped_loops']
    pads = [a for loop in loops for a in loop]
    target = [e for loop in loops for e in GROUPED[tuple(loop)]]
    src = source(pads)
    ys = arithmetic.check_same_forcing(src, target)
    require(src['primitive'] and len(src['word']) == 834 and sum(src['word']) == 1322
            and min(src['values']) > 283, 'grouped actual source control')
    x, cut = src['anchors'][0], 0
    for loop in loops:
        require(ys[cut] == h[0]*x+h[1], 'grouped actual boundary join')
        k, total, c = comp(*map(P, loop))
        x = (3**k*x+c)/2**total
        cut += k
    k, total, c, d, j, uniform = uniform_data(pads)
    q = src['values'][0].denominator
    require((k, total) == (417, 661) and q == d//43 and valuation(d, 43) == 1
            and valuation(c, 43) == 1 and j % 43, 'grouped 43 exception')
    require(ys[0].denominator == q and cycle_from_word(uniform)[0].denominator == 43*q,
            'localized grouped repair preserves denominator')


def carry_limits():
    pads = WITNESSES['resonant_padding']
    templates = {a: [(c, decode(c, a+4, a+8)) for c in words(a+4, a+8)] for a in set(pads)}
    rs = carry.residues(pads)
    for c0 in words(4, 8):
        require(carry.build(pads, rs, c0, None, templates) is None, 'complete unclocked carry absence')
    for clocks, expected in [((0, 1), 297), ((0, 1, 2), 710)]:
        dictionary = {(a, n, nn): [(2**n*c, decode(c, a+4, a+8+nn-n))
                                  for c in words(a+4, a+8+nn-n)]
                      for a in set(pads) for n in clocks for nn in clocks}
        maximum = 0
        for c0 in words(4, 8):
            found, size = clock.test(pads, c0, clocks, dictionary)
            require(found is None, 'complete carry absence at stated clocks')
            maximum = max(maximum, size)
        require(maximum == expected, 'complete carry layer size')
    x, xx = 1181597, 373865
    require((3**4*x+83)/F(256) == xx, 'actual residue-correction transient')
    left, right = [1181597,443099,664649,498487,747731], [2363195,3544793,2658595,3987893,373865]
    for values, exps in [(left, [3,1,2,1]), (right, [1,2,1,5])]:
        require(all(3*values[i]+1 == 2**e*values[i+1] for i, e in enumerate(exps)),
                'literal positive transient rows')
    y, yy = (40*x-3-40)//43, (40*xx-3-14)//43
    require((y, yy, 256*yy-81*y) == (1099159, 347781, 57) and 57 < 3**4-2**4,
            'least-residue lift below literal minimum')


def bounded_states():
    initial = {(0, 419), (1, -377), (1, 109)}
    for clocks, count in [(tuple(range(5)), 3), (tuple(range(-5, 5)), 15)]:
        known, frontier, adjacency = set(initial), set(initial), {}
        while frontier:
            new = set()
            for s in sorted(frontier):
                out = {t for a in range(5) for t, _ in states.successors(s, a, clocks)}
                adjacency[s] = out
                new |= out-known
            known |= new
            frontier = new
            require(len(known) <= 15, 'bounded-state finite closure')
        require(len(known) == count, 'complete reachable state count')
        for s in known-initial:
            reached, todo = set(), list(adjacency[s])
            while todo:
                t = todo.pop()
                if t not in reached:
                    reached.add(t)
                    todo.extend(adjacency[t]-reached)
            require(s not in reached, 'all added states are acyclic')


def canonical(word):
    k, total = len(word), sum(word)
    prefix, exponents = 0, []
    for j, e in enumerate(word):
        exponents.append(k*prefix-total*j)
        prefix += e
    offset = -min(exponents)
    coeff = [0]*k
    for e in exponents:
        q, r = divmod(e+offset, k)
        coeff[r] += 2**q
    return [2*coeff[-1]-coeff[0]]+[coeff[i-1]-coeff[i] for i in range(1, k)]


def norm(poly, k=None):
    k = len(poly) if k is None else k
    modulus = flint.fmpz_poly([-2]+[0]*(k-1)+[1])
    return core6(int(modulus.resultant(flint.fmpz_poly(poly))))


def order(a, modulus):
    for e in range(1, modulus):
        if pow(a, e, modulus) == 1:
            return e
    return 0


def norm_factors():
    word = [1,1,1,2,3]
    require(canonical(word) == [3,-1,1,0,-1] and norm(canonical(word)) == 139,
            'height-one norm counterexample')
    require(min(cycle_from_word(word)) == F(227, 13), 'height-one source minimum')
    row = WITNESSES['foreign_factor']
    word = row['word']
    k, total, p = len(word), sum(word), row['p']
    profile = row['profile']
    require(len(profile) == k and set(profile) == {0, 1}, 'height-one profile domain')
    s = total-k
    require(word == [1+int(j*total % k >= k-s)+profile[j*total % k]-profile[(j+1)*total % k]
                     for j in range(k)], 'foreign witness profile reconstructs its word')
    d, c, n = 2**total-3**k, numerator(word), norm(canonical(word))
    require((k, total, p, order(p, k)) == (61, 100, 13, 3), 'lower Frobenius order')
    require((str(d), str(c), str(n)) == (row['D'], row['C'], row['norm']), 'exact foreign-factor data')
    require(min(cycle_from_word(word)) == F(row['minimum']) >= 5, 'minimum-five foreign witness')
    require((valuation(d, p), valuation(c, p), valuation(n, p)) == (1, 0, 3), 'unmatched norm prime')
    common = flint.nmod_poly([-2]+[0]*(k-1)+[1], p).gcd(flint.nmod_poly(canonical(word), p))
    require(list(map(int, common.coeffs())) == [5,3,0,1], 'foreign cubic factor')
    require(n % d != 0, 'not a divisible-norm supplier refutation')
    rng = random.Random(8689)
    k, total, p = 37, 59, 5
    d = 2**total-3**k
    require(valuation(d, p) == 3 and order(p, k) == k-1, 'prime-power test domain')
    hist = [0]*4
    for _ in range(2500):
        profile = [0]*k
        s = total-k
        for start in range(1, s):
            chain = list(range(start, k, s))
            for r in chain[:rng.randrange(len(chain)+1)]:
                profile[r] = 1
        word = [1+int(j*total % k >= k-s)+profile[j*total % k]-profile[(j+1)*total % k]
                for j in range(k)]
        require(min(word) >= 1 and sum(word) == total, 'positive profile word')
        v = min(valuation(numerator(word), p), 3)
        require(min(valuation(norm(canonical(word)), p), 3) == v, 'full prime-power equality')
        hist[v] += 1
    require(hist == [1986, 427, 67, 20], 'deterministic valuation coverage')


def finite_unit_repair():
    examples = [([1,1,1,2,3], 139),
                ([1,1,1,2,2,2,1,3,1,2,2], 268783),
                ([1,1,1,2,2,1,2,1,2,2,2,1,3], 1489471)]
    for word, expected in examples:
        k, total = len(word), sum(word)
        initial = canonical(word)
        best = norm(initial)
        for sign in (-1, 1):
            unit = [1]*k if sign < 0 else [-1,1]+[0]*(k-2)
            value = initial[:]
            for _ in range(k+1):
                require(norm(value) == norm(initial), 'unit multiplication preserves norm core')
                shifted = value[:]
                for _ in range(k):
                    s, lead = total % k, 2**(total//k)
                    height = (k-1)//s
                    remainder = [0]*s
                    for i, coeff in enumerate(shifted):
                        q, r = divmod(i, s)
                        remainder[r] += coeff*3**q*lead**(height-q)
                    candidate = norm(remainder, k)
                    if candidate:
                        best = min(best, candidate)
                    shifted = [2*shifted[-1]]+shifted[:-1]
                nxt = [0]*k
                for i, x in enumerate(value):
                    for j, y in enumerate(unit):
                        q, r = divmod(i+j, k)
                        nxt[r] += x*y*2**q
                value = nxt
        d = 2**total-3**k
        require(best == expected > d and norm(initial) % d != 0,
                'finite unit-remainder failure outside divisible branch')


def additional_repairs():
    repairs = [
        ((4,0,2,3), F(614266399,4478976), F(1610806783,4478976)),
        ((4,1,3,1), F(59275289,663552), F(153409337,663552)),
        ((4,1,3,2), F(230062169,2985984), F(588124025,2985984)),
        ((4,3,0,2), F(11468705333,35831808), F(30291206357,35831808)),
    ]
    for loop, lam, mu in repairs:
        for pads in [(4,), loop]:
            word = fold((lam,mu), pads)
            require(word is not None, 'two-return common-chart repair')
            identity((lam,mu), (lam,mu), pads, word)
    h = F(59,18), F(29,18)
    for a in range(3,101):
        identity(h, h, [a], [2]+[1]*(a-3)+[2,1,1,3,1,1])
    h = F(1615,1024), F(1823,1024)
    u = [1,1,1,1,5,1]
    for tail in [(), (1,), (4,4,2,0)]:
        base = fold(h, (3,)+tail)
        require(base is not None, 'hub family base')
        for r in range(21):
            identity(h, h, (3,)+(2,)*r+tail, u*r+base)


def controls():
    for m, c, seed in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),
                       (3,5,19),(3,5,23),(3,5,187),(3,59,133),(3,59,217)]:
        values, word, x = [], [], seed
        while x not in values:
            require(len(values) < 100 and m*x+c > 0, 'finite positive native control')
            values.append(x)
            e = valuation(m*x+c, 2)
            word.append(e)
            x = (m*x+c)//2**e
        require(x == seed and cycle_from_word(word, m, c) == list(map(F, values)), 'native cycle')
        if gcd(len(word), sum(word)) == 1:
            k = len(word)
            modulus = flint.fmpz_poly([-2]+[0]*(k-1)+[1])
            full = abs(int(modulus.resultant(flint.fmpz_poly([c*v for v in canonical(word)]))))
            require(full % abs(2**sum(word)-m**k) == 0, 'physical full-forcing norm divisibility')
        if m == 3 and len(values) % 2 == 0:
            require(not any(values[(i+len(values)//2) % len(values)] == 2*v+c
                            for i, v in enumerate(values)), 'native controls lack actual opposite anchor')
    x, total = 27, 0
    for _ in range(16):
        e = valuation(3*x+1, 2)
        x, total = (3*x+1)//2**e, total+e
    require((x, total, 2**total*(27-x)) == (593,21,-1186988032), 'nonclosed transient boundary')


def main():
    evidence_parser(__doc__).parse_args()
    checker, start = Checker(), perf_counter()
    for check in [uniform_identities, joined_folds, classification.check, carry_limits,
                  bounded_states, norm_factors, finite_unit_repair, additional_repairs, controls]:
        print('CHECK:', check.__name__, flush=True)
        check()
        checker.check(check.__name__, True)
    print(f'Elapsed: {perf_counter()-start:.2f} seconds.', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
