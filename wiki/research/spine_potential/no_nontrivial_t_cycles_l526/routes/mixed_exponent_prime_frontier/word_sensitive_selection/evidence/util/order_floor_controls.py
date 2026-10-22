"""Finite order-floor diagnostics and their exact conductor interfaces.

The owning main.py is the sole entry point. The census proves only its stated
finite range; it does not verify a source theorem or an eventual threshold.
"""

from __future__ import annotations

from math import lcm
from typing import Any

from util.repeated_factors import original_data
from util.structural_selectors import factors, need, orders, valuation

from tools import Checker


def composite_order(base: int, modulus: int) -> int:
    """Certify every prime-power order, then take their exact lcm."""
    return lcm(*(orders(p, e, [base])[0] for p, e in factors(modulus).items()))


def run(checker: Checker, controls: dict[str, Any]) -> None:
    """Reproduce the bounded census and keep whole/local orders separate."""
    expected = [
        (3, 1, 5, 4),
        (4, 1, 13, 12),
        (4, 2, 7, 3),
        (5, 1, 29, 28),
        (5, 2, 23, 11),
        (5, 3, 5, 4),
        (6, 1, 61, 60),
        (6, 2, 55, 20),
        (6, 3, 37, 36),
        (7, 2, 119, 24),
        (7, 4, 47, 23),
        (8, 2, 247, 36),
        (8, 3, 229, 76),
        (8, 4, 175, 60),
        (8, 5, 13, 12),
        (9, 3, 485, 48),
        (9, 4, 431, 43),
        (10, 5, 781, 70),
        (12, 6, 3367, 36),
    ]
    found = []
    for a in range(2, 201):
        for k in range(1, a):
            d = 2**a - 3**k
            if d <= 1:
                break
            residue = 1
            for t in range(1, a + 74):
                residue = 2 * residue % d
                if residue == 1:
                    found.append((a, k, d, t))
                    break
    need(found == expected, 'complete order-floor census through A=200')
    need(
        [(a, k) for a, k, _, t in found if t < a] == [(4, 2), (5, 3)],
        'all strict short-order cells in the finite range',
    )
    for a, k, d, t in found:
        need(composite_order(2, d) == t, 'independent minimal-order certification')
        m = (2**t - 1) // d
        need(2**t - 1 == m * d and m % 2 == 1, 'exact odd quotient')
        v = valuation(m * 3**k - 1, 2)
        expected_v = min(a, t) if a != t else a + valuation(m - 1, 2)
        need(v == expected_v, 'the 2-adic valuation bridge retains t')
        r = int(valuation(m, 3))
        if m == 3**r:
            exponent = k + r
            need(
                v == (1 if exponent % 2 else 2 + valuation(exponent, 2)),
                'dependent 2-adic face uses exact LTE',
            )
        s = composite_order(3, d)
        n = (3**s - 1) // d
        need(3**s - 1 == n * d and n % 3 != 0, 'exact 3-adic unit quotient')
        v = valuation(n * 2**a + 1, 3)
        expected_v = min(k, s) if k != s else k + valuation(n + 1, 3)
        need(v == expected_v, 'the 3-adic bridge has a plus sign')
        r = int(valuation(n, 2))
        if n == 2**r:
            exponent = a + r
            need(
                v == (0 if exponent % 2 == 0 else 1 + valuation(exponent, 3)),
                'dependent 3-adic face uses exact LTE',
            )
    checker.check(
        'order floors: complete finite census and signed valuation bridges', True
    )

    rows = {row['name']: row for row in controls['cases']}
    data = [
        original_data(rows[name]['word']) for name in ('pair_size_failure', 'same_cell')
    ]
    need([row['g'] for row in data] == [1, 5], 'same-cell original gcds differ')
    for row in data:
        need(row['D'] == 5077565, 'the compared words have the same full conductor')
        need(factors(row['D']) == {5: 1, 71: 1, 14303: 1}, 'all components retained')
        need(
            [composite_order(base, row['D']) for base in (2, 3)] == [1001140, 1001140],
            'large whole-conductor orders coexist with different word gcds',
        )
    need(orders(5, 1, [2, 3]) == [4, 4], 'no large-order descent to the selected prime')
    need(
        orders(71, 1, [2, 3]) == [35, 35] and orders(14303, 1, [2, 3]) == [7151, 7151],
        'the full order is the lcm of all local components',
    )
    checker.check(
        'order floors: whole-conductor order is not a numerator selector', True
    )
