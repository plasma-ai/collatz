#!/usr/bin/env python3
"""Leg 2 — exhaustive t-scan cross-check by direct orbit simulation.

Route: opposite enumeration direction to leg 1 (scan anchors t = 2..60,
derive K from each member) and a different schedule primitive: k(x) is
computed as ((x**p).bit_length() - 1) // q' — exact for s1 since
floor(floor(log2 y)/n) = floor(log2(y)/n) for integer n — with no
while-loop search (the author) and no boundary inequalities (leg 1).
Windows are read by literally iterating T. Traversal multiplicities
for K in [4, 24] are collected from the scan and asserted against the
statement, as are all response coordinates.

Exact arithmetic: integers only, no floats.

Failing inputs (per check): an extra or missing traversing t for some
K in [4, 24] within the scan range; any simulated window datum off the
statement's response vectors; a c = 2 scanned member with an even K,
K <= t - 1, or word 1^K. MUTATE=1 makes the c = 1 expectation demand
depth 2 endpoints and this leg must exit nonzero.
"""

import os
import sys

FAIL = []


def check(label, ok):
    print(('PASS ' if ok else 'FAIL ') + label)
    if not ok:
        FAIL.append(label)


def nu2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def sched(x, p, qp):
    return ((x ** p).bit_length() - 1) // qp


def window(x0, k):
    x, word = x0, []
    for _ in range(k):
        word.append(x % 2)
        x = t_map(x)
    reads0 = (x0, x0 + 1, x0 - 1, x0 + 3, 3 * x0 + 1)
    reads1 = (x, x + 1, x - 1, x + 3, 3 * x + 1)
    return {'word': word, 'o': sum(word),
            'D': tuple(nu2(b) - nu2(a) for a, b in zip(reads0, reads1)),
            'h0': x0 % 16, 'h1': x % 16, 'x_end': x,
            'depth': nu2(x + 1)}


def main():
    mutate = os.environ.get('MUTATE') == '1'
    T_MAX = 60

    trav = {(1, 2): {}, (1, 1): {}, (2, 1): {}}
    for (p, qp) in trav:
        for t in range(2, T_MAX + 1):
            K = sched(2 ** t - 1, p, qp)
            trav[(p, qp)].setdefault(K, []).append(t)

    # ---- c = 1/2 ----
    ok = True
    for K in range(4, 25):
        ts = trav[(1, 2)].get(K, [])
        ok = ok and ts == [2 * K + 1, 2 * K + 2]
        for t in ts:
            wd = window(2 ** t - 1, K)
            ok = (ok and wd['word'] == [1] * K and wd['o'] == K
                  and wd['D'] == (0, -K, 0, 0, 0)
                  and wd['h0'] == wd['h1'] == 15
                  and wd['depth'] == t - K and wd['depth'] >= K + 1)
    check('c=1/2 scan (t <= 60): traversal multiset and simulated CLIMB '
          'base responses match the statement for K in [4,24]', ok)

    # ---- c = 1 ----
    ok = True
    want_depth = 2 if mutate else 1
    for K in range(4, 25):
        ts = trav[(1, 1)].get(K, [])
        ok = ok and ts == [K + 1]
        wd = window(2 ** (K + 1) - 1, K)
        ok = (ok and wd['word'] == [1] * K and wd['o'] == K
              and wd['x_end'] == 2 * 3 ** K - 1
              and wd['depth'] == want_depth
              and wd['D'] == (0, -K, nu2(3 ** K - 1), nu2(3 ** K + 1),
                              nu2(3 ** (K + 1) - 1))
              and wd['h0'] == 15 and wd['h1'] == (2 * 3 ** K - 1) % 16)
    check('c=1 scan (t <= 60): unique traversal at t = K+1 and simulated '
          'response = C1 base + LTE deltas, endpoint 2*3^K - 1 at depth '
          f'{want_depth}, gamma 15 -> (2*3^K - 1) mod 16', ok)

    # ---- c = 2 ----
    ok = True
    for K, ts in trav[(2, 1)].items():
        for t in ts:
            if t >= 2:
                ok = ok and K == 2 * t - 1 and K % 2 == 1 and K > t - 1
                wd = window(2 ** t - 1, K)
                ok = (ok and wd['word'] != [1] * K
                      and wd['word'][:t] == [1] * t
                      and wd['word'][t] == 0)
    for K in range(4, 25):
        ok = ok and all(t < K + 1 for t in trav[(2, 1)].get(K, []))
    check('c=2 scan (t <= 60): every scanned anchor member t >= 2 '
          'traverses exactly K = 2t-1 (odd, > t-1), its word breaks at '
          'position t, and no member has t >= K+1 for K in [4,24]', ok)

    print(f'\nleg2: {len(FAIL)} failing check(s)')
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
