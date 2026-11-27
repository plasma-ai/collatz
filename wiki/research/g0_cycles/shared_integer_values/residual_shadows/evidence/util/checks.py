"""Witness checks, independent of exploratory output and private scratch."""

import json
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path

from flint import nmod_poly

from .arithmetic import (
    A,
    SHARED,
    X,
    denominator_factors,
    evaluate,
    factors,
    family,
    lane,
    modular_polynomial,
    source_summary,
)

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def certificates(word):
    word, eps, f = A.normalize(word)
    rec = A.inspect(word)
    h0, _ = A.stabilize(f, eps)
    h1, _ = A.stabilize([2*v for v in h0], eps)
    c2 = gcd(A.core(A.norm(f, eps, True)), A.core(A.norm(h0, eps)),
             A.core(A.norm(h0, eps, True)), A.core(A.norm(h1, eps)),
             A.core(A.norm(h1, eps, True)))
    return rec['entry_pair'], rec['stable_pair'], c2


def rotation_and_controls():
    ones = {3, 6, 9, 13, 16, 19, 23, 26, 29, 32, 35, 39, 42, 45, 48}
    word = [1 if i in ones else 2 for i in range(49)]
    d, ns = A.numerators(word)
    A.require(sum(word) == 83 and A.primitive(word), 'primitive ramification word')
    A.require(A.normalize(word)[0] == word, 'permitted ramification root')
    A.require(d == 9432107227686415868059325 and
              min(ns) == 28323976263550147696125695 and min(ns) > 3*d,
              'exact in-domain ramification source')
    A.require(gcd(d, ns[0]) == 5 and A.ALGEBRA.valuation(d, 5) == 2,
              'true content and closing valuation')
    fp, fm = X**50-3*2**83, 3*X**48-2**83
    cp, cm = 0, 0
    for cut in range(49):
        rotated = word[cut:] + word[:cut]
        polynomial = A.polynomial([1]*49, rotated)
        ap, am = A.core(fp.resultant(polynomial)), A.core(fm.resultant(polynomial))
        cp, cm = gcd(cp, ap), gcd(cm, am)
        A.require(int(polynomial(3)) % 5 == 0 and int(polynomial(3)) % 25 != 0
                  and ap % 25 == 0, 'full-power surplus at every phase')
    A.require((cp, cm) == (25, 5) and certificates(word) == (5, 5, 5),
              'exact rotated and repaired certificate gcds')
    controls = json.loads((SHARED / 'cyclic_norms/evidence/assets/witnesses.json').read_text())['controls']
    A.require(len(controls) == 7, 'complete retained physical control set')
    for row in controls:
        w, multiplier, forcing = row['word'], row['m'], row['c']
        _, _, values = A.forced_source([forcing]*len(w), w, multiplier)
        A.require(all(y > 0 and y.denominator == 1 for y in values),
                  'positive ordinary integer control')
        A.require(all(multiplier*values[i]+forcing == 2**e*values[(i+1) % len(w)]
                      for i, e in enumerate(w)), 'full physical forcing and closure')


def family_checks():
    for t, expected in ((1, 5), (2, 45), (3, 195)):
        word, eps, f, mark = family(t)
        d, numerator, least, _ = source_summary(word)
        A.require(mark == expected and least > 78*d, 'fixed-base exact family source')
        A.require(A.ALGEBRA.valuation(d, 5) == t+1 and numerator % 5,
                  'entire denominator five-part absent from true content')
        A.require(evaluate(f, eps, -3, 5**(t+1)) == 0, 'full entry shadow')
        print('FAMILY', t, 'length', len(word), 'second mark', mark, flush=True)
    expected = json.loads((ASSETS / 'finite_inputs.json').read_text())['large_bases']
    for record in expected:
        n, m, i, j = [record[key] for key in ('n', 'm', 'i', 'j')]
        lower = {173: 56, 307: 12}[n]
        word, eps, f, actual = family(1, n, m, i, j)
        d, numerator, least, _ = source_summary(word)
        # The exact mark is retained in the input record below; source identity
        # and modular conditions also verify this construction independently.
        A.require(actual == record['second_mark'] and least > lower*d,
                  'higher-base source and literal mark')
        A.require(evaluate(f, eps, -3, 25) == 0 and numerator % 5 and
                  A.ALGEBRA.valuation(d, 5) == 2, 'higher-base full shadow')
    n, m = 17, 27
    eps = A.balanced(n, m)
    a, b = 3**n, 2**m
    prefixes = A.ALGEBRA.prefixes(eps)
    p0 = int(A.polynomial([1]*n, eps)(-3))
    ci, cj = [2**prefixes[k]*(-3)**(n-1-k) for k in (1, 15)]
    A.require((p0, ci, cj) == (100424773, -57395628, -50331648),
              'signed residual coefficients')
    rho = Fraction(a, b)
    bound = Fraction((b-a)*(abs(p0)+abs(ci)+abs(cj)), b*b)
    bound /= (1-rho**7)*(1-rho**15)
    A.require(0 < bound < Fraction(565, 1000), 'strict same-root cofactor bound')
    A.require(gcd(b-a, 21) == 1 and (b-a)//5 == 1015513,
              'full-power true residual content bound constants')


def coupled_input(t, left, right):
    q = 5**t
    return lane(17, 27, 1, 15, [0, 0, 1],
                [int(k in (left, right)) for k in range(q)])


def coupled_checks():
    for t, left, right, neutral_degree, upper_degree in (
            (1, 0, 3, 136, 2), (3, 28, 81, 4216, 4), (4, 240, 313, 21216, 6)):
        word, eps, f = coupled_input(t, left, right)
        k, total, p, q = len(word), sum(word), 3, 5**t
        d, numerator, least, _ = source_summary(word)
        dd, h3, _ = denominator_factors(17, 27, p, q)
        g = gcd(d, numerator)
        A.require(d == dd and g == h3 and g % 5 and least > 54*d,
                  'exact content and same-source height')
        A.require(A.ALGEBRA.valuation(d, 5) == t+1 and
                  evaluate(f, eps, -3, 5**(t+1)) == 0, 'full entry prime power')
        h, _ = A.stabilize([2*v for v in f], eps)
        f0 = nmod_poly([-pow(2, total, 5) % 5]+[0]*(k-1)+[1], 5)
        fp = nmod_poly([-3*pow(2, total, 5) % 5]+[0]*k+[1], 5)
        ph = modular_polynomial(h, eps, 5)
        gn, gp = ph.gcd(f0), ph.gcd(fp)
        A.require((gn.degree(), gp.degree()) == (neutral_degree, upper_degree)
                  and min(neutral_degree, upper_degree) >= t+1,
                  'Sylvester nullity certifies all displayed prime powers')
        index = {(b % p, b % q): b for b in range(p*q)}

        def block(a, b):
            start = 17*index[a, b]
            return h[start:start+17]

        origin = block(0, 0)
        separated = all(all(v == aa+bb-cc for v, aa, bb, cc in
                            zip(block(a, b), block(a, 0), block(0, b), origin))
                        for a in range(p) for b in range(q))
        A.require(separated, 'exact integer period decomposition after stabilization')
        common = modular_polynomial(f, eps, 101).gcd(modular_polynomial(h, eps, 101))
        A.require(common.degree() == 17*(p-1)*(q-1),
                  'maximal exact common factor; entry is monic')
        if t == 1:
            A.require(least > 80*d, '255-state minimum exceeds eighty')
            hh, rr = factors(17, 27, p, q, f, eps)
            fpz, fmz = X**(k+1)-3*2**total, 3*X**(k-1)-2**total
            ap, am = A.core(fpz.resultant(rr)), A.core(fmz.resultant(rr))
            cpm = h3*gcd(ap, am)
            b1, a1 = A.core(A.norm(h, eps)), A.core(A.norm(h, eps, True))
            c2 = gcd(h3*ap, b1, a1)
            A.require(int(hh(3)) == h3 and cpm == c2 == 25*g < d
                      and gcd(d, c2) == 25*g and b1 == 0, 'complete 255-state resultants')
            A.require(evaluate(h, eps, -3, 25) == 10 and
                      [a for a in range(5) if gp(a) == 0] == [1, 2],
                      'failed same-root persistence and actual replacement roots')
        print('COUPLED', k, 'nullities', neutral_degree, upper_degree, flush=True)


def carry(values, eps, start):
    u, path = start, []
    for v, e in zip(values, eps):
        u = (3*u+v)//2**e
        path.append(u)
    return u, path


def carry_checks():
    base = A.balanced(17, 27)
    _, _, values = A.forced_source([1]*17, base)
    bound = int(4*values[0])
    A.require(bound == 830 and min(values) > 108, 'exact base carry and height bounds')
    background = []
    for block in range(3):
        f = [2]*17
        f[1] = 4 if block == 2 else 2
        background.extend(f)
    table = [carry(background, base*3, u)[0] for u in range(bound+1)]
    A.require(min(table) >= 0 and max(table) <= bound, 'invariant carry interval')
    fixed = [u for u, image in enumerate(table) if image == u]
    A.require(fixed == [131, 148, 161, 167, 175, 182, 188, 197, 205, 212,
                        220, 229, 236, 238, 247, 248, 259, 269, 280],
              'nineteen distinct persistent background carries')
    lengths = []
    for initial in range(bound+1):
        u, seen = initial, set()
        while table[u] != u:
            A.require(u not in seen, 'no nontrivial carry cycle')
            seen.add(u)
            u = table[u]
        lengths.append(len(seen))
    A.require(max(lengths) == 19, 'complete transient length in the finite table')
    _, eps, f = coupled_input(1, 0, 3)
    _, odometer = A.stabilize([2*v for v in f], eps)
    closed, path = carry([2*v for v in f], eps, odometer[0])
    A.require(closed == odometer[0] and path[:-1] == odometer[1:],
              'same literal odometer at every vertex')
    low, steps = 0, 0
    while True:
        nxt, _ = carry([2*v for v in f], eps, low)
        if nxt == low:
            break
        A.require(low < nxt <= bound, 'bounded least fixed-carry iteration')
        low, steps = nxt, steps+1
    A.require(low == odometer[0] == 161 and steps == 4, 'least actual closed carry')


def block_word(bits):
    return sum(([3, 1, 1] if bit else [2, 1] for bit in bits), [])


def zero_blocks():
    count = 0
    for blocks in range(1, 9):
        for bits in product((0, 1), repeat=blocks):
            word = block_word(bits)
            polynomial = A.polynomial([1]*len(word), word)
            derivative = int(polynomial.derivative()(-4))
            A.require(polynomial(-4) == 0, 'zero-block concatenation')
            if 0 in bits:
                last = max(j for j, bit in enumerate(bits) if bit == 0)
                A.require(derivative != 0 and A.ALGEBRA.valuation(abs(derivative), 2)
                          == 2*len(word)-last-4, 'unique lowest derivative valuation')
            else:
                A.require(derivative == 0 and polynomial.derivative().derivative()(-4) != 0,
                          'pure block multiplicity exactly two')
            count += 1
    A.require(count == 510, 'complete binary block grid')
    word = [2, 1, 3, 1, 2, 2, 1, 1, 1, 4, 1, 2, 1, 1]
    d, _, least, _ = source_summary(word)
    pp = A.polynomial([1]*len(word), word)
    normalized = A.normalize(word)[0]
    nn = A.polynomial([1]*len(word), normalized)
    sums = A.ALGEBRA.prefixes(word)
    delta = [len(word)*sums[i]-sum(word)*i for i in range(len(word))]
    A.require([i for i, value in enumerate(delta) if value == min(delta)] == [9]
              and Fraction(least, d) == Fraction(15123965, 3605639),
              'unique permitted splice cut and exact minimum')
    A.require(A.primitive(word) and least > 3*d and pp(-4) == pp.derivative()(-4) == 0
              and nn(-4) == 130023424, 'normalization removes the engineered double root')


def full_lane_record(row):
    n, m, p, q, i, j, style = [row[key] for key in ('n', 'm', 'p', 'q', 'i', 'j', 'style')]
    first = [int(a == p-1) for a in range(p)]
    second = [int(a != q-1) if style == 0 else int(a == q-1) for a in range(q)]
    word, eps, f = lane(n, m, i, j, first, second)
    d, numerator, least, _ = source_summary(word)
    hh, rr = factors(n, m, p, q, f, eps)
    _, h3, ss = denominator_factors(n, m, p, q)
    A.require(int(hh(3)) == h3 and least//d == row['minimum_floor'], 'factor and exact height')
    g = gcd(d, numerator)
    A.require(g == h3*gcd(ss, int(rr(3))), 'full true content identity')
    k, total = len(word), sum(word)
    fp, fm = X**(k+1)-3*2**total, 3*X**(k-1)-2**total
    A.require(A.core(fp.resultant(hh)) == A.core(fm.resultant(hh)) == h3,
              'full common-factor resultant identity')
    ap, am = A.core(fp.resultant(rr)), A.core(fm.resultant(rr))
    cpm = h3*gcd(ap, am)
    h1, _ = A.stabilize([2*v for v in f], eps)
    c2 = gcd(h3*ap, A.core(A.norm(h1, eps)), A.core(A.norm(h1, eps, True)))
    A.require(cpm == row['Cpm0_over_g']*g and c2 == row['C2_over_g']*g
              and cpm < d and c2 < d, 'both complete retained strict certificates')
    if (n, i, j, style) == (29, 1, 27, 1):
        A.require(g == h3 and cpm == c2 == 155*g and gcd(d, c2) == g,
                  '174-state exact alias and denominator cap')
        h2, _ = A.stabilize([2*v for v in h1], eps)
        A.require(gcd(c2, A.core(A.norm(h2, eps)), A.core(A.norm(h2, eps, True))) == g,
                  'third actual observation removes this particular alias')
    print('LANES', n, m, i, j, style, 'ratios', cpm//g, c2//g, flush=True)


def finite_grids():
    inputs = json.loads((ASSETS / 'finite_inputs.json').read_text())
    A.require(len(inputs['lanes']) == 20 and len(inputs['zero_blocks']) == 6,
              'complete retained grid sizes')
    for row in inputs['lanes']:
        full_lane_record(row)
    for row in inputs['zero_blocks']:
        aa, bb = row['a'], row['b']
        bits = [((j+1)*aa)//(aa+bb)-(j*aa)//(aa+bb) for j in range(aa+bb)]
        word = A.normalize(block_word(bits))[0]
        d, numerator, least, _ = source_summary(word)
        A.require(A.primitive(word) and least//d == row['minimum_floor'], 'zero-block source height')
        g = gcd(d, numerator)
        A.require(g == row['g'] and certificates(word) == (row['Cpm'], g, g),
                  'exact zero-block certificates')
        print('ZERO BLOCKS', len(word), 'minimum floor', least//d, flush=True)
