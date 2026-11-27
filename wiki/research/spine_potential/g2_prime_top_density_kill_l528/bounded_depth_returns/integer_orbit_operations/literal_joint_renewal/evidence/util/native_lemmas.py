"""Exact costs, return secants, and the bounded-cycle-shadow first test.

These are elementary author checks. They do not prove the cofinal supplier.
"""

from __future__ import annotations

import itertools
import json
import random
from fractions import Fraction as F
from math import gcd
from support import output_path

from pc_coupled import original_pair, history, v
from reserve_replay import lit


def primitive(a, b):
    g = gcd(a, b) * (1 if a > 0 else -1)
    return a // g, b // g


def costs():
    rng = random.Random(11332)
    counts = dict(positive_cost=0, binary_max=0, return_secants=0)
    for n, p in [
        (1, 3),
        (31, 3),
        (27, 3),
        (1783422971, 3),
        (109777992601182043, 3),
        (13, 5),
    ]:
        hs = history(n, 180, p)
        for _ in range(500):
            state = hs[rng.randrange(1, 160)]
            t, X, s, C = state
            a, b = rng.randrange(1, 20), rng.randrange(-40, 41)
            c, e = rng.randrange(1, 20), rng.randrange(-40, 41)
            r, q = primitive(a, b), primitive(c, e)
            if r == q or r[0] * X + r[1] == 0 or q[0] * X + q[1] == 0:
                continue
            z = original_pair(n, state, r, q, p)
            if X <= z['B']:
                continue
            eps = F(z['B'], X)
            for (A, B), Q, P in zip(z['rays'], z['Q'], (z['P1'], z['P2'])):
                E = A * n + B
                J = abs(E) // 2 ** v(E, 2)
                theta = F(E, A)
                lit.need(
                    Q * J == abs(theta) / (1 + abs(theta - n)),
                    'exact original odd-core cost',
                )
                lit.need(
                    (1 - eps) / (1 + eps) <= Q * J <= n,
                    'both source-quality comparisons',
                )
                lit.need(
                    F(P * J, n) <= F(P) / Q <= P * J * (1 + eps) / (1 - eps),
                    'both paid row bounds',
                )
                counts['positive_cost'] += 1
            lit.need(
                2 ** max(z['beta']) * 2 * z['M'] * (X + z['B'])
                >= min(r[0], q[0]) * (X - z['B']) ** 2,
                'binary maximum pays the product',
            )
            counts['binary_max'] += 1
    fixtures = [
        (1783422971, 3, (49, 35, 52, 48, 1)),
        (1783422971, 3, (32, 31, 38, 32, 1)),
        (129999294555010143092735, 3, (95, 83, 99, 71, 1)),
        (129999294555010143092735, 3, (87, 81, 99, 75, 5)),
        (13, 5, (10, 4, 15, 4, 2)),
    ]
    secants = []
    for n, p, (i, bi, j, bj, q) in fixtures:
        hs = lit.history(n, j + 2, p)
        li = lit.partial_rows(lit.original(n, i, p), bi, p)[q]
        lj = lit.partial_rows(lit.original(n, j, p), bj, p)[q]
        Di, Dj = 2 ** li['k'] * li['p'], 2 ** lj['k'] * lj['p']
        h = j - i
        o = hs[j]['s'] - hs[i]['s']
        C = (hs[j]['C'] - p**o * hs[i]['C']) // 2**i
        A = 2**h * Dj - p**o * Di
        left = lit.pair(li, lj, hs[i])
        right = lit.pair(li, lj, hs[j])
        lit.need(left is not None and right is not None, 'nonzero literal pair')
        lit.need(left['local'] == primitive(A, -Di * C), 'complete left return secant')
        lit.need(
            right['local'] == primitive(A, -Dj * C), 'complete right return secant'
        )
        theta = F(left['E'], left['ray'][0])
        Si = F(2**i * hs[i]['x'], p ** hs[i]['s'])
        Sj = F(2**j * hs[j]['x'], p ** hs[j]['s'])
        lit.need(theta < Si or theta > Sj, 'positive-weight secant is exterior')
        counts['return_secants'] += 1
        secants.append(
            dict(
                n=n,
                p=p,
                tuple=(i, bi, j, bj, q),
                Di=Di,
                Dj=Dj,
                C=C,
                left=left['local'],
                right=right['local'],
                tied=li['k'] - v(hs[i]['x'], 2) == lj['k'] - v(hs[j]['x'], 2),
                stopped_numerators=(li['p'], lj['p']),
                theta=theta,
            )
        )
    return dict(counts=counts, secants=secants)


def languages():
    for bits in itertools.product(('110', '101'), repeat=3):
        word = ''.join(bits)
        for shift in range(3):
            lit.need(
                word[shift : shift + 6] != '101010',
                'no positive-cycle shadow of length six',
            )
    for bits in itertools.product(('110', '101'), repeat=4):
        if any(bits[i] == bits[i + 1] == bits[i + 2] for i in range(2)):
            continue
        word = ''.join(bits)
        for shift in range(3):
            segment = word[shift : shift + 9]
            lit.need(
                not all(segment[j] == segment[j % 3] for j in range(9)),
                'no period-three shadow of length nine',
            )
    out = []
    for n, length, restricted in [
        (1783422971, 54, False),
        (109777992601182043, 70, True),
    ]:
        hs = lit.history(n, length + 1)
        maxima = {1: 0, -5: 0, -7: 0, -10: 0}
        for t in range(length - 8):
            X = hs[t]['x']
            lit.need(v(X - 1, 2) <= 5, 'actual positive-cycle binary precision bounded')
            if restricted:
                for root in (-5, -7, -10):
                    lit.need(
                        v(X - root, 2) <= 8, 'actual signed-cycle precision bounded'
                    )
            for root in maxima:
                maxima[root] = max(maxima[root], v(X - root, 2))
        out.append(dict(n=n, length=length, restricted=restricted, maxima=maxima))
    return out


def source_normalizer():
    out = []
    for n, p in [(31, 3), (1783422971, 3), (109777992601182043, 3), (13, 5)]:
        hs = lit.history(n, 500, p)
        seen = set()
        odd = []
        checked = 0
        for t, z in enumerate(hs):
            S = F(2**t * z['x'], p ** z['s'])
            product = F(n)
            for X in odd:
                product *= F(p * X + 1, p * X)
            lit.need(S == product, 'exact source normalizer product')
            lit.need(
                (S / n) ** (2 * p) <= F(n + 2 * len(odd) - 1, n - 1),
                'ordinary distinct odd values give the polynomial normalizer bound',
            )
            checked += 1
            if z['x'] in seen or z['x'] < n:
                break
            seen.add(z['x'])
            if z['x'] % 2:
                odd.append(z['x'])
        out.append(
            dict(n=n, p=p, checked=checked, last_t=t, last_S=S, odd_inputs=len(odd))
        )
    return out


if __name__ == '__main__':
    out = dict(
        costs=costs(), language=languages(), source_normalizer=source_normalizer()
    )
    output_path('native_lemmas.json').write_text(
        json.dumps(out, default=str, indent=2) + '\n'
    )
    print(json.dumps(out, default=str))
