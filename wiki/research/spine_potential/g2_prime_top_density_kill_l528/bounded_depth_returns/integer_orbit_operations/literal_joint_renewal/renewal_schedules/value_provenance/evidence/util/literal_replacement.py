"""Exact literal replacement and post-deadline storage witness.

The two literal descriptors are the complete required inputs. Every original,
weight, complete gcd and local price is rebuilt; no discovery scan is required.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd

from literal_inverse import lit


def run() -> dict[str, object]:
    """Rebuild two literal originals and check all prices in their finite window."""
    n = 59718906902231428199135911
    hs, D = lit.complete_history(n)
    descriptors = [(89, 86, 92, 88, 20), (104, 87, 106, 83, 2)]

    def checked(condition: bool, reason: str) -> None:
        if not condition:
            raise ArithmeticError(reason)

    rows = []
    for desc in descriptors:
        i, o, j, v, q = desc
        left = lit.partial_rows(lit.original(n, i), o)[q]
        right = lit.partial_rows(lit.original(n, j), v)[q]
        base = lit.pair(left, right, hs[71])
        prices = []
        locals_ = []
        for t in range(71, 113):
            r = lit.pair(left, right, hs[t])
            checked(
                r['ray'] == base['ray'] and r['Q'] == base['Q'],
                'unchanged original and quality',
            )
            P = r['price']
            Z = r['local'][0] * hs[t]['x'] + r['local'][1]
            K = abs(Z) // (2 ** lit.val2(Z) * 3 ** lit.order(Z, 3))
            N = F(P) / r['Q']
            checked(F(P * K, n) <= N, 'complete native price lower bound')
            prices.append(N)
            locals_.append({'t': t, 'local': r['local'], 'g': r['g'], 'N': N})
        rows.append(
            {
                'descriptor': desc,
                'ray': base['ray'],
                'Q': base['Q'],
                'E': base['E'],
                'W': (
                    2 ** (i + left['k']) * left['p'],
                    2 ** (j + right['k']) * right['p'],
                ),
                'G': base['G'],
                'prices': prices,
                'locals': locals_,
            }
        )
    checked(rows[0]['ray'] != rows[1]['ray'], 'two different primitive originals')
    first_descent = next(z['t'] for z in hs if z['x'] < n)
    checked(first_descent == 149, 'exact source floor exit')
    passing = []
    for t in range(72, 113):
        if D[t] != 3 * lit.val2(hs[t]['x'] + 1):
            continue
        mix = (rows[0]['prices'][t - 71] * rows[1]['prices'][t - 71]) ** 2 / F(
            hs[t]['x']
        )
        store = [
            rows[0 if u < t else 1]['prices'][u - 71] ** 4 / F(hs[u]['x'])
            for u in range(71, 113)
        ]
        if mix <= 1 and max(store) <= 1:
            passing.append(
                {
                    't': t,
                    'depth': lit.val2(hs[t]['x'] + 1),
                    'mixed': mix,
                    'storage_max': max(store),
                }
            )
    checked(
        any(z['t'] == 106 for z in passing), 'literal replacement at full-pd cut106'
    )
    old_only = max(
        rows[0]['prices'][t - 71] ** 4 / F(hs[t]['x']) for t in range(71, 113)
    )
    checked(
        old_only <= 1,
        'the replacement also stores alone through112; renewal is not forced here',
    )

    # Storage remains legal after the binary deadline, at its full price.
    run_n = 4194303
    run_hs, _ = lit.complete_history(run_n)
    run_rows = []
    for t in range(1, 54):
        z = run_hs[t]
        a = 2**t
        b = 3 ** z['s'] - z['C']
        g = gcd(a, b)
        N = F(max(a, abs(b)), g * 2**21)
        run_rows.append(
            {
                't': t,
                'X': z['x'],
                'local': (a // g, b // g),
                'N': N,
                'stored': z['x'] >= N**4,
            }
        )
    checked(run_rows[22]['N'] == F(1, 1048576), 'exact price at23')
    checked(all(z['stored'] for z in run_rows[:49]), 'fixed run original stored1..49')
    checked(
        not run_rows[49]['stored'], 'first storage failure50 for fixed run original'
    )
    result = {
        'n': n,
        'first_descent': first_descent,
        'rows': rows,
        'passing_switches': passing,
        'old_only_storage_max': old_only,
        'run_original_countercheck': run_rows,
    }
    return result
