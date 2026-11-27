"""Exact polynomial challenge tests and the seven-row quintic exception."""

from __future__ import annotations

import itertools
from fractions import Fraction

import sympy as sp

from .checks import require
from .literal_closure import close
from .ternary_tests import odd_part, support


def run(data):
    word = [1, 1, 2, 2, 1, 1, 1]
    states = [2375]
    rows = []
    for e in word:
        y, f = odd_part(3 * states[-1] + 1)
        require(f == e, 'Exact obligation failed: f == e')
        rows.append((states[-1], e, y))
        states.append(y)
    triple = close(rows, 3, 1)
    require(
        triple['complete'] and len(triple['values']) == 7,
        "Exact obligation failed: triple['complete'] and len(triple['values']) == 7",
    )
    n, y = (3214483, 4821725)
    S = support([Fraction(x) for row in rows for x in (3 * row[0], 3 * row[0] + 1)])
    require(
        3 * n + 1 == 2 * y and 3 * n not in triple['values'],
        "Exact obligation failed: 3 * n + 1 == 2 * y and 3 * n not in triple['values']",
    )
    require(
        set(support([Fraction(3 * n), Fraction(3 * n + 1)])) <= set(S),
        'Exact obligation failed: set(support([Fraction(3 * n), Fraction(3 * n + 1)])) <= set(S)',
    )
    matches = []
    modulus = 2 ** (sum(word) + 1)
    for n0 in range(1, modulus, 2):
        x = n0
        for e in word:
            y_, a = odd_part(3 * x + 1)
            if a != e:
                break
            x = y_
        else:
            matches.append(n0)
    require(
        matches == [327] and modulus == 1024,
        'Exact obligation failed: matches == [327] and modulus == 1024',
    )
    constants = 1387 * 2465
    ks = [int(d) for d in sp.divisors(constants) if d % 4 == 1]
    require(
        len(ks) == 16 and ks == list(map(int, sp.divisors(5 * 17 * 29 * 73))),
        'Exact obligation failed: len(ks) == 16 and ks == list(map(int, sp.divisors(5 * 17 * 29 * 73)))',
    )
    all_pair_ks = [int(d) for d in sp.divisors(3 * constants) if d % 4 == 1]
    require(len(all_pair_ks) == 32, 'Exact obligation failed: len(all_pair_ks) == 32')
    ineligible = []
    for K in sorted(set(all_pair_ks) - set(ks)):
        T = 3 * (324 * K + 1387) * (576 * K + 2465) // K
        require(
            3 * (324 * K + 1387) * (576 * K + 2465) % K == 0,
            'Exact obligation failed: 3 * (324 * K + 1387) * (576 * K + 2465) % K == 0',
        )
        require(
            T % 3 and (256 * K + 1095) % 3 == 0,
            'Exact obligation failed: T % 3 and (256 * K + 1095) % 3 == 0',
        )
        ineligible.append(dict(K=K, parameter=T))
    family = []
    for K in ks:
        ns = [
            256 * K + 1095,
            384 * K + 1643,
            576 * K + 2465,
            432 * K + 1849,
            324 * K + 1387,
            486 * K + 2081,
            729 * K + 3122,
            (2187 * K + 9367) // 2,
        ]
        require(
            all((odd_part(3 * x + 1) == (z, e) for x, z, e in zip(ns, ns[1:], word))),
            'Exact obligation failed: all((odd_part(3 * x + 1) == (z, e) for x, z, e in zip(ns, ns[1:], word)))',
        )
        require(
            all((x % 3 for x in ns)),
            'Exact obligation failed: all((x % 3 for x in ns))',
        )
        newn = ns[4] * ns[2] // K
        newy = ns[7] * ns[0] // K
        require(
            ns[4] * ns[2] % K == 0 and ns[7] * ns[0] % K == 0,
            'Exact obligation failed: ns[4] * ns[2] % K == 0 and ns[7] * ns[0] % K == 0',
        )
        require(
            3 * newn + 1 == 2 * newy and newn % 3,
            'Exact obligation failed: 3 * newn + 1 == 2 * newy and newn % 3',
        )
        family.append(dict(K=K, states=ns, new_row=(newn, 1, newy)))
    X = sp.Symbol('X')
    tested = 0
    polynomial = []
    for w in [(1, 1, 1), (1, 2, 1), (2, 1, 3)]:
        bs = [sp.Rational(0)]
        A = 0
        for i, e in enumerate(w):
            bs.append(bs[-1] + sp.Rational(2**A, 3 ** (i + 1)))
            A += e
        for h in itertools.product(range(-2, 3), repeat=3):
            if not any(h):
                continue
            ratio = sp.prod((((X + bs[i + 1]) / (X + bs[i])) ** h[i] for i in range(3)))
            F = sp.cancel(1 / (ratio - 1))
            P, Q = sp.fraction(F)
            ispoly = sp.degree(Q, X) == 0
            interval = False
            for left in range(3):
                for right in range(left + 1, 4):
                    for sign in [-1, 1]:
                        interval |= (
                            tuple((sign if left <= i < right else 0 for i in range(3)))
                            == h
                        )
            require(ispoly == interval, (w, h, F))
            if ispoly:
                require(
                    sp.degree(P, X) == 1,
                    'Exact obligation failed: sp.degree(P, X) == 1',
                )
            if sum(h) == 1:
                ise = sum((e == 1 for e in h)) == 1 and sum((e == 0 for e in h)) == 2
                require(ispoly == ise, (w, h, F))
            if ispoly:
                polynomial.append(dict(word=w, h=h, parameter=str(F)))
            tested += 1
    out = dict(
        word=word,
        states=states,
        rows=rows,
        support=S,
        eligible_bound=2 * 3 ** (len(S) - 2),
        triple_fixed=triple['values'],
        new_row=(n, 1, y),
        residue=matches[0],
        modulus=modulus,
        integer_family=family,
        ineligible_pairs=ineligible,
        polynomial_tests=tested,
        polynomial_hits=polynomial,
    )
    return out
