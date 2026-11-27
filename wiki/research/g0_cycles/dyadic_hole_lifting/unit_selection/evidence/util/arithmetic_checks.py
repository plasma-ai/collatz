"""Exact checks of the immunity identities and two arithmetic qualifications.

The all-K single-drop tail is conditional on Rhin's published inequality;
the proof of that implication is in the owning immunity page. No source theorem is certified
by this finite script.
"""

from math import gcd
from .cross_block import data, need, strip


def check_word(w, ns, d):
    K = len(w)
    E = sum(w)
    D = (1 << E) - 3**K
    h = gcd(*(a - 1 for a in w))
    M = (1 << h) - 1
    need(min(ns) > d and h > 0 and (D > 0), 'specified positive nontrivial cycle')
    G = gcd(*(n + d for n in ns))
    diff = gcd(*(n - ns[0] for n in ns))
    need(gcd(G, d) == 1 and 2 * M % G == 0, 'upper all-phase gcd divisibility')
    need(G % (M // gcd(D, M)) == 0, 'new lower all-phase gcd divisibility')
    need(strip(G) == strip(diff), 'same zero-sum norm obstruction')
    for i, a in enumerate(w):
        need((1 << a) * ns[(i + 1) % K] == 3 * ns[i] + d, 'every literal integer row')
        need(
            (2 * (ns[(i + 1) % K] + d) - 3 * (ns[i] + d)) % M == 0,
            'exact shifted recurrence modulo M',
        )
    if gcd(D, M) == 1 and h % 2:
        need(G == 2 * M, 'coprime odd-h case has exact Q=M')
    return (K, E, h, d, G, strip(G))


def run():
    for name in ('W1', 'W2'):
        w, d, ns, ts, ls, un = data(name)
    for d, start in ((13, 211), (47, 65), (499, 5773), (1631, 6305), (1909, 2059)):
        ns = []
        w = []
        n = start
        while n not in ns:
            ns.append(n)
            m = 3 * n + d
            a = (m & -m).bit_length() - 1
            w.append(a)
            n = m >> a
        need(n == start, 'near-immune comparison closes')
        result = check_word(w, ns, d)
        need(
            min((strip(ns[i] - ns[j]) for i in range(len(ns)) for j in range(i))) < d,
            'each recorded comparison already has a pair certificate',
        )
    count = 0
    for A in range(-50, 51):
        for B in range(-20, 21):
            if not B:
                continue
            g = gcd(A, B)
            unit = g // strip(g)
            for t in range(-5, 6):
                vals = [A + (t + j) * B for j in range(3)]
                need(
                    any((v and abs(v) // strip(v) <= 2 * unit for v in vals)),
                    'three-term smooth-part bound',
                )
                count += 1
    for K in range(2, 128):
        E = (3**K).bit_length()
        need((1 << E) - 3**K > (1 << E - K) - 1, 'single-drop finite remainder')
    need(1 << 127 > 256**14, 'single-drop tail base inequality')
    need(
        128 < 2 * (128 - 14), 'geometric majorant for the induction ratio is below two'
    )
    need(1 << 1054 < 3**665, 'recommended 665-cell has the wrong sign')
    return {'valuation_triples': count}
