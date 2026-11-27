"""Exact mixed-context, pair-spacing and prefix countercontrols.

Inputs live in ../assets/context_words.json. All output is returned to the
owner entry point; no scratch files or discovery seeds are required.
"""
from __future__ import annotations

import itertools
import json
from fractions import Fraction
from math import gcd
from pathlib import Path


from tools import Checker

CHECKER = Checker(quiet=True)


def require(ok, text):
    CHECKER.check(text, ok)
    if not ok:
        raise ArithmeticError(text)


def affine(word, q=3, c=1):
    E = C = 0
    for a in word:
        C = q * C + c * (1 << E)
        E += a
    return E, C


def orbit(word, q=3, c=1):
    E, C = affine(word, q, c)
    D = (1 << E) - q ** len(word)
    x = Fraction(C, D)
    xs = []
    for a in word:
        require(x > 0 and x.numerator % 2 == x.denominator % 2 == 1,
                'positive odd localized state')
        xs.append(x)
        y = q * x + c
        n = y.numerator
        require(n > 0 and (n & -n).bit_length() - 1 == a,
                'literal prescribed valuation')
        x = y / (1 << a)
    require(x == xs[0], 'rational closure')
    return D, xs


def rotate(w, i):
    return w[i:] + w[:i]


def past(w, i, m):
    return tuple(w[(i-m+j) % len(w)] for j in range(m))


def future(w, i, f):
    return tuple(w[(i+j) % len(w)] for j in range(f))


def entrance(word, q=3, c=1):
    E, C = affine(word, q, c)
    M = 1 << (E + 1)
    return (((1 << E) - C) * pow(q ** len(word), -1, M)) % M, M


def joint_residue(p, f, q=3, c=1):
    """Current source, given the complete past p and complete future f."""
    r2, M2 = entrance(f, q, c)
    Ep, Cp = affine(p, q, c)
    Mq = q ** len(p)
    rq = Cp * pow(1 << Ep, -1, Mq) % Mq if Mq > 1 else 0
    z = (rq-r2) * pow(M2, -1, Mq) % Mq if Mq > 1 else 0
    return r2 + M2*z, M2*Mq


def first_in_interval(r, modulus, lo, hi):
    """lo <= integer < hi, with exact integer endpoints."""
    n = lo + (r-lo) % modulus
    return n if n < hi else None


def local_crt(word, xs, q=3, c=1):
    """Adaptive binade test and the conservative global gluing test."""
    M = max(x.numerator // x.denominator + 1 for x in xs)
    global_m = 0
    while 4*q**global_m <= q*M + abs(c):
        global_m += 1
    adaptive, global_bad = [], []
    for i, x in enumerate(xs):
        require(x >= 1, 'binade test is for states at least one')
        U = 1 << (x.numerator // x.denominator).bit_length()
        m = 0
        while q**m <= U:
            m += 1
        r, mod = joint_residue(past(word, i, m), (word[i],), q, c)
        candidate = first_in_interval(r, mod, U//2, U)
        if candidate is None:
            adaptive.append({'i': i, 'm': m, 'a': word[i],
                             'lo': U//2, 'hi': U, 'residue': r, 'modulus': mod})
        r, mod = joint_residue(past(word, i, global_m), (word[i],), q, c)
        if first_in_interval(r, mod, 1, M+1) is None:
            global_bad.append(i)
    integral = all(x.denominator == 1 for x in xs)
    require(bool(global_bad) != integral, 'global local-gluing equivalence')
    require(bool(adaptive) != integral, 'adaptive local-gluing equivalence')
    return {'adaptive_failures': len(adaptive), 'adaptive_first': adaptive[:1],
            'global_m': global_m, 'global_failures': len(global_bad)}


def pair_tests(w, xs):
    """All actual pair distances, not the unrelated global orbit spread."""
    K = len(w)
    min_context = min_full = None
    context_bad = full_bad = 0
    for i, j in itertools.combinations(range(K), 2):
        f = m = E = 0
        while f < K and w[(i+f) % K] == w[(j+f) % K]:
            E += w[(i+f) % K]
            f += 1
        while m < K and w[(i-m-1) % K] == w[(j-m-1) % K]:
            m += 1
        require(m+f < K, 'primitive readings differ')
        d = abs(xs[i]-xs[j])
        modulus = (1 << (E+1))*3**m
        ratio = d/modulus
        shifted = abs(xs[(i+f) % K]-xs[(j+f) % K])/(2*3**(m+f))
        require(ratio == shifted, 'two-sided ratio equals shifted past ratio')
        rec = (ratio, i, j, m, f, E)
        if min_context is None or ratio < min_context[0]:
            min_context = rec
        context_bad += ratio < 1
        n = d.numerator
        n >>= (n & -n).bit_length()-1
        while n % 3 == 0:
            n //= 3
        full = Fraction(n, d.denominator)
        if min_full is None or full < min_full[0]:
            min_full = (full, i, j)
        full_bad += full < 1
    return {'pairs': K*(K-1)//2, 'context_bad': context_bad,
            'context_min': str(min_context[0]), 'context_min_float': float(min_context[0]),
            'context_where': min_context[1:], 'full_two_prime_bad': full_bad,
            'full_min': str(min_full[0]), 'full_min_float': float(min_full[0]),
            'full_where': min_full[1:]}


def four_sum(xs):
    sums = sorted((xs[i]+xs[j], i, j)
                  for i in range(len(xs)) for j in range(i, len(xs)))
    best = None
    zero = 0
    for a, b in zip(sums, sums[1:]):
        d = b[0]-a[0]
        if not d:
            zero += 1
        elif best is None or d < best[0]:
            best = (d, a[1:], b[1:])
    return {'value': str(best[0]), 'approx': float(best[0]),
            'negative': best[1], 'positive': best[2], 'zero_adjacent_sums': zero}


def hole_prefixes(w, xs):
    H = (max(xs).numerator // max(xs).denominator).bit_length()-2
    if H < 0:
        return {'holes': 0}
    b = 1 << H
    inds = [i for i, x in enumerate(xs)
            if x < 2*b and w[i] == 1 and 3*x+1 >= 4*b]
    bounds = [(b, 2*b), ((4*b+1)//3, 2*b)]
    rows = []
    for i in inds:
        cuts = []
        for lo, hi in bounds:
            for f in range(1, 2*len(w)+2):
                r, mod = entrance(future(w, i, f))
                if first_in_interval(r, mod, lo, hi) is None:
                    cuts.append({'f': f, 'E': sum(future(w, i, f)),
                                 'r': r, 'modulus': mod, 'lo': lo, 'hi': hi,
                                 'word': future(w, i, f)})
                    break
            else:
                cuts.append(None)
        rows.append({'i': i, 'annulus': cuts[0], 'hole_interval': cuts[1]})
    return {'H': H, 'holes': len(inds), 'indices': inds, 'cuts': rows,
            'longest_return': max((j-i for i, j in zip(inds, inds[1:]+[inds[0]+len(w)])), default=0)
            if inds else None}


def controls():
    answer = []
    for q, c, values in (
        (3, 1, (1,)), (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27)),
    ):
        w = tuple(((q*x+c) & -(q*x+c)).bit_length()-1 for x in values)
        _, xs = orbit(w, q, c)
        require(xs == list(values), 'specified literal control')
        answer.append({'q': q, 'c': c, 'values': values,
                       'local': local_crt(w, xs, q, c)})
    return answer


def short_word_gluing():
    count = 0
    integer_count = 0
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for K in range(1, 7):
            ceiling = (q**K).bit_length()
            E = ceiling if c > 0 else ceiling-1
            if E < K:
                continue
            for cuts in itertools.combinations(range(1, E), K-1):
                endpoints = (0,)+cuts+(E,)
                w = tuple(b-a for a, b in zip(endpoints, endpoints[1:]))
                _, xs = orbit(w, q, c)
                if min(xs) < 1:
                    continue
                local_crt(w, xs, q, c)
                count += 1
                integer_count += all(x.denominator == 1 for x in xs)
    return {'words_checked': count, 'integer_words_preserved': integer_count}


def insufficient_depth():
    w = (1, 2, 1, 2, 2)
    _, xs = orbit(w)
    reps = []
    for i, x in enumerate(xs):
        U = 1 << (x.numerator//x.denominator).bit_length()
        r, mod = joint_residue(past(w, i, 1), (w[i],))
        n = first_in_interval(r, mod, U//2, U)
        require(n is not None, 'every fixed-depth local class is inhabited')
        reps.append(n)
    require(any((3*reps[i]+1)/(1 << w[i]) != reps[(i+1) % len(w)]
                for i in range(len(w))), 'fixed-depth representatives do not glue')
    require(all(x.denominator == 13 for x in xs), 'fixed-depth nonintegral control')
    return {'word': w, 'states': list(map(str, xs)), 'representatives': reps}


def integer_shadow(w):
    """Full future-prefix feasibility need not fail within one return."""
    H, h = 10, 1623
    x, path = h, [h]
    for a in w:
        n = 3*x+1
        require(n % (1 << a) == 0 and (n >> a) % 2 == 1, 'shadow exact exponent')
        x = n >> a
        path.append(x)
    require(x == 1619, 'shadow target')
    require(all(y < 4096 for y in path), 'shadow remains below new ceiling')
    require(not any(y < 2048 and y % 4 == 3 and 3*y+1 >= 4096
                    for y in path[1:-1]), 'shadow is first return')
    r, modulus = entrance(w)
    require(r == h, 'whole word has ordinary entrance witness')
    _, xs = orbit(w)
    hp = hole_prefixes(w, xs)
    require(hp['H'] == H and hp['indices'] == [0], 'rational single-return guards')
    require(hp['cuts'][0]['hole_interval']['f'] > len(w), 'no pre-return prefix obstruction')
    return {'path': path, 'fixed': str(xs[0]), 'prefix_residue': r, 'modulus': modulus,
            'hole_prefixes': hp, 'local': local_crt(w, xs)}


def run():
    data = json.loads((Path(__file__).resolve().parent.parent/'assets/context_words.json').read_text())
    result = {'controls': controls(), 'short_word_gluing': short_word_gluing(),
              'insufficient_depth': insufficient_depth(), 'generic': {}, 'comparison': {}}
    for key, raw in data['generic'].items():
        w = tuple(raw)
        D, xs = orbit(w)
        require(len(w) == 306 and sum(w) == 485, 'generic cell')
        require(len(set(xs)) == 306 and gcd(D, affine(w)[1]) == 1, 'generic primitive full denominator')
        rec = {'pair_tests': pair_tests(w, xs), 'hole_prefixes': hole_prefixes(w, xs),
               'local': local_crt(w, xs)}
        if key == 'seed_2':
            rec['four_sum'] = four_sum(xs)
            require(rec['pair_tests']['full_two_prime_bad'] == 0, 'seed 2 really passes pairs')
            require(Fraction(rec['four_sum']['value']) < 1, 'seed 2 fails four-value integrality')
        else:
            require(rec['pair_tests']['context_bad'] > 0, 'other generic words fail actual context spacing')
        require(all(row['hole_interval'] is not None for row in rec['hole_prefixes']['cuts']),
                'every generic hole has a prefix obstruction')
        result['generic'][key] = rec
    for key, raw in data['comparison'].items():
        w = tuple(raw)
        _, xs = orbit(w)
        result['comparison'][key] = {'hole_prefixes': hole_prefixes(w, xs),
                                     'local': local_crt(w, xs)}
    w = (1, 1, 3)
    D, xs = orbit(w)
    require(xs == [Fraction(19, 5), Fraction(31, 5), Fraction(49, 5)], 'pair-congruence control')
    require(xs[2]-xs[0] == 6 and affine(rotate(w, 2))[1] % D != 0,
            'one integer difference does not imply an integer reading')
    result['single_pair_counterexample'] = {'word': w, 'states': list(map(str, xs))}
    _, xs = orbit((1, 2, 2))
    require(all(4 <= x < 8 for x in xs), 'rational all-new-odd cycle')
    require(hole_prefixes((1, 2, 2), xs)['holes'] == 0, 'rational top scale can have no holes')
    result['rational_all_odd'] = list(map(str, xs))
    result['shadow'] = integer_shadow(tuple(data['shadow']))
    return result
