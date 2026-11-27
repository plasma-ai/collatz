"""Joint equal-block charge identities, with analytic carry recurrence tests."""
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path
from local_lifts import source
from paths import OUTPUT, ASSETS
HERE = OUTPUT

def numerator(word, mu=3):
    s, b = (0, 0)
    for e in word:
        s = mu * s + 2 ** b
        b += e
    return s

def joint(word1, word2, mu=3, c=1):
    if not (len(word1) == len(word2) and sum(word1) == sum(word2)):
        raise AssertionError('Failed exact obligation: len(word1) == len(word2) and sum(word1) == sum(word2)')
    a, k = (sum(word1), len(word1))
    b, u = (2 ** a, mu ** k)
    s1, s2 = (numerator(word1, mu), numerator(word2, mu))
    d, h = (b - u, b + u)
    n, bits, D = source(word1 + word2, mu, c)
    x, y = (F(n[0], D), F(n[a], D))
    if not x + y == F(c * (s1 + s2), d):
        raise AssertionError('Failed exact obligation: x + y == F(c * (s1 + s2), d)')
    if not y - x == F(c * (s1 - s2), h):
        raise AssertionError('Failed exact obligation: y - x == F(c * (s1 - s2), h)')
    if not math.gcd(d, h) == 1:
        raise AssertionError('Failed exact obligation: math.gcd(d, h) == 1')
    U, V = (x + y, y - x)
    lattice = U.denominator == V.denominator == 1 and int(U) % 2 == int(V) % 2 == 0
    lattice = lattice and (int(U) - int(V)) % 4 == 2
    if not lattice == (x.denominator == y.denominator == 1 and int(x) % 2 == int(y) % 2 == 1):
        raise AssertionError('Failed exact obligation: lattice == (x.denominator == y.denominator == 1 and int(x) % 2 == int(y) % 2 == 1)')
    if not d * x + b * V == c * s1:
        raise AssertionError('Failed exact obligation: d * x + b * V == c * s1')
    if not d * x - u * V == c * s2:
        raise AssertionError('Failed exact obligation: d * x - u * V == c * s2')
    return {'A_half': a, 'K_half': k, 'd': str(d), 'h': str(h), 'S1': str(s1), 'S2': str(s2), 'sum': str(U), 'gap': str(V), 'minimum_at_first': n[0] == min(n), 'primitive': len(set(n)) == len(n), 'ordinary_endpoints': lattice}

def all_words(a, k):
    for cuts in itertools.combinations(range(1, a), k - 1):
        yield [v - u for u, v in zip((0,) + cuts, cuts + (a,))]

def first_collision():
    cases = []
    for k in range(2, 11):
        a = (3 ** k).bit_length()
        h = 2 ** a + 3 ** k
        seen = {}
        for w in all_words(a, k):
            s = numerator(w)
            r = s % h
            if r in seen:
                s0, w0 = seen[r]
                if not s0 != s:
                    raise AssertionError('Failed exact obligation: s0 != s')
                return {'word1': w, 'word2': w0, 'joint': joint(w, w0), 'preceding_cases': cases}
            seen[r] = (s, w)
        cases.append({'a': a, 'k': k, 'tested': len(seen)})
    return {'collision': None, 'cases': cases}

def carry_test():
    controls = []
    for a, k in [(5, 3), (8, 5), (11, 7)]:
        words = list(all_words(a, k))
        for w1, w2 in zip(words, reversed(words)):
            s1, s2 = (numerator(w1), numerator(w2))
            lhs = 2 ** w1[0] * numerator(w1[1:]) - 2 ** w2[0] * numerator(w2[1:])
            if not lhs == s1 - s2:
                raise AssertionError('Failed exact obligation: lhs == s1 - s2')
        controls.append({'a': a, 'k': k, 'pairs': len(words)})
    return controls

def main():
    retained = json.loads((ASSETS / 'two_blocks.json').read_text())
    reports = []
    for word in retained:
        k = len(word) // 2
        reports.append(joint(word[:k], word[k:]))
    report = {'retained_two_ended': reports, 'initial_carry': carry_test(), 'nonballot_collision_test': first_collision()}
    (HERE / 'lattice.json').write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
