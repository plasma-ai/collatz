"""Exact arithmetic checks for complete return cells; author evidence."""

from __future__ import annotations

from math import gcd

from .checks import require


def source(word):
    k, a = (len(word), sum(word))
    pref = 0
    minimum = 0
    at = 0
    for j, e in enumerate(word):
        discrepancy = k * pref - j * a
        if discrepancy < minimum:
            minimum = discrepancy
            at = j
        pref += e
    w = word[at:] + word[:at]
    carry = 0
    pref = 0
    for e in w:
        carry = 3 * carry + (1 << pref)
        pref += e
    delta = (1 << a) - 3**k
    require(delta > 0 and gcd(k, a) == 1, 'delta > 0 and gcd(k, a) == 1')
    g = gcd(delta, carry)
    n, d = (carry // g, delta // g)
    numerators = []
    ls = []
    pref = 0
    for j, e in enumerate(w):
        ls.append(pref - j * a // k)
        numerators.append(n)
        q = 3 * n + d
        require(
            q % (1 << e) == 0 and q // (1 << e) % 2 == 1,
            'q % (1 << e) == 0 and q // (1 << e) % 2 == 1',
        )
        n = q >> e
        pref += e
    require(
        n == numerators[0] and min(ls) == 0 and (ls.count(0) == 1),
        'n == numerators[0] and min(ls) == 0 and (ls.count(0) == 1)',
    )
    order = sorted(range(k), key=lambda j: j * a % k)
    cn = [n << l for n, l in zip(numerators, ls)]
    require(
        [cn[j] for j in order] == sorted(cn), '[cn[j] for j in order] == sorted(cn)'
    )
    require(max(cn) < 2 * cn[0], 'max(cn) < 2 * cn[0]')
    return (w, numerators, d, ls, order, cn[0])
