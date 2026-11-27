"""Exact L2691/L2692 controls, modular repairs and bounded dilation census."""

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from .model import (compositions, legal_heights, numerator, profile, replay,
                    rho, targets_by_words, valuation2)
from .modular_transport import literal, search, setup
from .sign_block_checks import decode

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def canonical(word):
    word = tuple(word)
    return min(word[i:] + word[:i] for i in range(len(word)))


def primitive(word):
    return all(word != word[i:] + word[:i]
               for i in range(1, len(word)) if len(word) % i == 0)


def necklaces(length, total):
    """Fixed-weight lexicographic necklaces; require full primitive period.

    The recurrence either copies the digit one current period back, or
    increases that digit and sets the candidate period to its position.
    Remaining digits are at least the first digit, giving the sum bounds.
    Digits are exponents minus one. Rooted enumeration checks this generator
    independently through half-length seven in check_census.
    """
    digits = [0] * (length + 1)

    def generate(j, period, remaining):
        if j > length:
            if period == length and remaining == 0:
                yield tuple(x + 1 for x in digits[1:])
            return
        left, z = length - j, digits[j - period]
        if z + left * digits[1] <= remaining:
            digits[j] = z
            yield from generate(j + 1, period, remaining - z)
        upper = remaining // (left + 1) if j == 1 else remaining - left * digits[1]
        for z in range(digits[j - period] + 1, upper + 1):
            digits[j] = z
            yield from generate(j + 1, j, remaining - z)

    yield from generate(1, 1, total - length)


def source_checks(rows, need):
    for row in rows:
        w, f = row['word'], row['f']
        p = profile(w)
        # Independent forward affine composition for the fixed point.
        slope, offset = Fraction(1), Fraction(0)
        for e in w:
            slope, offset = 3 * slope / 2**e, (3 * offset + 1) / 2**e
        x = offset / (1 - slope)
        for i, e in enumerate(w):
            need(x == p['x'][i] and x.denominator == f, 'reduced source phase')
            x = (3 * x + 1) / 2**e
        need(x == p['x'][0], 'independent source seam')
        fD, d = gcd(f, p['D']), gcd(f, p['M'])
        need(f == fD * d and gcd(d, 6 * fD) == 1, 'coprime conductor split')
        for i in range(2 * p['t']):
            S, U = p['S'][i], p['U'][i]
            P = 2**p['ell'][i] * p['x'][i]
            Q = 2**p['rr'][i] * p['x'][(i + p['t']) % (2 * p['t'])]
            need(S.denominator == fD and U.denominator == d, 'entire S/U denominator split')
            need(gcd(f, int(f * S)) == d, 'modular phase conductor')
            need(gcd(int(f * P), d) == gcd(int(f * Q), d) == 1, 'source endpoints are M units')
            NB = p['D'] * min(P, Q)
            need(NB.denominator == d, 'minimum numerator full-U gate')
            need((NB.denominator == 1 and NB % p['D'] == 0) == (f == 1), 'joint ordinary gate')
        if p['t'] <= 14:
            G = p['D'] // fD
            for q in legal_heights(p['alpha'], p['H'][:p['t']]):
                N = numerator(p['c'], q)
                if N % G == 0:
                    R = f * N // p['D']
                    need(R == d * (N // G), 'every actual target is zero modulo fM')


def trace_checks(rows, need):
    for row in rows:
        p, S, B = setup(row['word'], row['f'])
        state = row['cut'], B[row['cut']]
        for step in row['construction']:
            need(tuple(step['before']) == state, 'contiguous construction')
            i, R = state
            if step['operation'] == 'double':
                nxt = i, 2 * R % S[i]
            else:
                need(step['operation'] == 'literal', 'named edge operation')
                nxt = literal(p, S, row['f'], state)
            need(nxt == tuple(step['after']) and 0 < nxt[1] < S[nxt[0]], 'construction edge')
            state = nxt
        need(state == tuple(row['target_state']), 'construction reaches specified target')
        i, R = state
        w = row['word']
        rp = profile(w[i:] + w[:i])
        path = replay(rp, R, row['f'])
        need(path is not None and path[-1] == R, 'unedited complete literal target seam')
        q = tuple(map(valuation2, path[:-1]))
        N = numerator(rp['c'], q)
        need(q == tuple(row['q']) and N == row['N'], 'target heights and numerator')
        need(row['f'] * N == p['D'] * R, 'entire target conductor')
        decoded = decode(rp, N)
        need(decoded['accepted'] and tuple(decoded['q']) == q, 'independent target decoding')


def fixed_cut_checks(rows, need):
    for row in rows:
        w, f, i = row['word'], row['f'], row['bad_cut']
        p, S, B = setup(w, f)
        need(primitive(w) and min(p['x']) > 0, 'primitive positive fixed-cut control')
        need(all(u.denominator == 1 for u in p['U']), 'fixed-cut control has full unit U')
        need(p['H'][i] == 3 and abs(p['U'][i]) == 1
             and p['U'][i] * p['U'][i + 1] < 0, 'unit crossing cut')
        need(all(s.denominator == f for s in p['S']), 'ordinary S is absent at every phase')
        G = p['D'] // f
        ts = targets_by_words(w, f)
        hs = {numerator(p['c'], q) // G
              for q in legal_heights(p['alpha'], p['H'][:p['t']])
              if numerator(p['c'], q) % G == 0}
        need(set(ts) == hs, 'independent complete target enumerations')
        need(len(ts) == (7 if f == 47 else 46), 'fixed-cut target count')
        if f == 2617:
            need(min(p['x']) == Fraction(4247, 2617), 'size-retaining counterexample')
        orbit, R = set(), B[i]
        while R not in orbit:
            orbit.add(R)
            R = 2 * R % S[i]
        need(R == B[i] and len(orbit) == row['binary_order'], 'complete periodic binary orbit')
        signed = orbit | {(-R) % S[i] for R in orbit}
        need(len(signed) == 2 * row['binary_order'], 'exact signed orbit size')
        values = {z['path'][i] for z in ts.values()}
        need(not signed & values, 'signed binary orbit misses every target')
        need(S[i] % 3 == 0 and f % 3 != 0 and all(R % 3 for R in values), 'multiplication by three cannot repair')
        rp = profile(w[i:] + w[:i])
        need(all(not decode(rp, G * R)['accepted'] for R in signed), 'all orbit numerators reject exactly')
        good = row['good_cut']
        R = pow(2, row['good_exponent'], S[good]) * B[good] % S[good]
        gp = profile(w[good:] + w[:good])
        path = replay(gp, R, f)
        need(path is not None and path[-1] == R, 'another cut supplies a literal target')
        V = path[(i - good) % p['t']]
        need(V == row['transported_target_at_bad_cut'] and V in values and V not in signed,
             'literal transport leaves the failed binary orbit')


def dilation_checks(rows, need):
    for row in rows:
        p, S, B = setup(row['word'], row['f'])
        f, t, m = row['f'], p['t'], 2**row['exponent']
        G = p['D'] // f
        quotients = [m * b // s for b, s in zip(B, S, strict=True)]
        folded = [m * b % s for b, s in zip(B, S, strict=True)]
        E = []
        for i, alpha in enumerate(p['alpha']):
            j = (i + 1) % t
            L = 2**alpha * B[j] - 3 * B[i]
            value = (m * L - quotients[i] * f * (1 + 2**p['H'][i])
                     - 2**alpha * (quotients[j] - quotients[i]) * S[j])
            need(value == 2**alpha * folded[j] - 3 * folded[i], 'full modular reset identity')
            E.append(value)
        path = replay(p, row['target'], f)
        need(path is not None and path[-1] == path[0] == folded[0], 'dilation target seam')
        q = list(map(valuation2, path[:-1]))
        z = [R - V for R, V in zip(path[:-1], folded, strict=True)]
        delta = [f * 2**h - e for h, e in zip(q, E, strict=True)]
        need(z[0] == 0 and any(z), 'nonzero phase correction with zero endpoint')
        need(all(2**p['alpha'][i] * z[(i + 1) % t] - 3 * z[i] == delta[i]
                 for i in range(t)), 'every compensating carry')
        need(sum(c * d for c, d in zip(p['c'], delta, strict=True)) == 0, 'whole reset compensation')
        need((m * G * B[0]) % (G * S[0]) == numerator(p['c'], q), 'modular numerator selection')


def empty_checks(rows, need):
    for row in rows:
        p, S, B = setup(row['word'], row['f'])
        result = search(row['word'], row['f'], row['cut'], cap=row['states'] + 1)
        need(result['complete'] and not result['accepted'], 'complete empty generated component')
        states = result['states']
        need(len(states) == row['states'], 'exact component size')
        # Check closure and seam failure separately from the search traversal.
        for i, R in states:
            V = 2 * R % S[i]
            need(V == 0 or (i, V) in states, 'binary closure certificate')
            q = valuation2(R)
            if q <= p['H'][i] and (3 * R + row['f'] * 2**q) % 2**p['alpha'][i] == 0:
                V = (3 * R + row['f'] * 2**q) // 2**p['alpha'][i]
                j = (i + 1) % p['t']
                if 0 < V < S[j] and valuation2(V) <= p['H'][j]:
                    need((j, V) in states, 'literal closure certificate')
            rp = dict(p, alpha=p['alpha'][i:] + p['alpha'][:i],
                      H=p['H'][i:i + p['t']], S=p['S'][i:i + p['t']])
            path = replay(rp, R, row['f'])
            need(path is None or path[-1] != R, 'independent no-half-seam certificate')
        for i in range(p['t']):
            need((i, B[i]) in states and (i, S[i] - B[i]) in states, 'both entire source spines')
    capped = search(rows[0]['word'], rows[0]['f'], rows[0]['cut'], cap=1)
    need(not capped['accepted'] and not capped['complete'], 'state cap is inconclusive')


def check_census(need):
    data = json.loads((ASSETS / 'dilation_witnesses.json').read_text())
    keys, occupied, nontrivial, above_one = set(), 0, 0, 0
    for row in data['sources']:
        w, f = row['word'], row['f']
        key = f, canonical(w)
        need(key not in keys, 'distinct source rotation class')
        keys.add(key)
        p, S, B = setup(w, f)
        need(p['x'][0].denominator == f and primitive(w)
             and len(set(p['H'])) > 1 and all(u.denominator == 1 for u in p['U']),
             'full-U primitive changing-height witness')
        if row.get('empty'):
            G = p['D'] // f
            need(f == 191 and all(numerator(p['c'], q) % G
                 for q in legal_heights(p['alpha'], p['H'][:p['t']])), 'retained empty half cell')
            continue
        i = row['cut']
        R = pow(2, row['exponent'], S[i]) * B[i] % S[i]
        need(R == row['target'], 'retained binary exponent witness')
        rp = profile(w[i:] + w[:i])
        path = replay(rp, R, f)
        need(path is not None and path[-1] == R, 'retained binary witness is a target')
        occupied += 1
        nontrivial += p['D'] // f > 1
        above_one += min(p['x']) > 1
    need((len(keys), occupied, nontrivial, above_one) == (316, 315, 172, 78), 'finite witness coverage')

    expected = {tuple(w) for w in data['small_census']}
    got, rooted = set(), set()
    for t in range(2, 9):
        for a in range(t, 2 * t):
            if 2**a <= 3**t:
                continue
            M = 2**a + 3**t
            for w in necklaces(2 * t, 2 * a):
                if rho(w) % M == 0 and len(set(profile(w)['H'])) > 1:
                    got.add(w)
            if t <= 7:
                for w in compositions(2 * t, 2 * a):
                    if rho(w) % M == 0 and primitive(w):
                        cw = canonical(w)
                        if len(set(profile(cw)['H'])) > 1:
                            rooted.add(cw)
    need(got == expected and len(got) == 161, 'complete primitive full-U census through t=8')
    need(rooted == {w for w in got if len(w) <= 14} and len(rooted) == 40,
         'independent rooted comparison through t=7')
    need(all((profile(w)['x'][0].denominator, w) in keys for w in got), 'census covered by target witnesses')


def check_modular(need):
    data = json.loads((ASSETS / 'modular_transport.json').read_text())
    source_checks(data['sources'], need)
    trace_checks(data['constructions'], need)
    fixed_cut_checks(data['fixed_cut_failures'], need)
    dilation_checks(data['dilations'], need)
    empty_checks(data['empty_components'], need)
    for row in data['odd_counts']:
        p = profile(row['word'])
        G = p['D'] // gcd(p['D'], row['f'])
        heights = {tuple(q) for q in legal_heights(p['alpha'], p['H'][:p['t']])
                   if numerator(p['c'], q) % G == 0}
        words = targets_by_words(row['word'], row['f'])
        need(heights == {z['q'] for z in words.values()} and len(heights) == row['targets'],
             'complete odd target cardinality')
    check_census(need)
