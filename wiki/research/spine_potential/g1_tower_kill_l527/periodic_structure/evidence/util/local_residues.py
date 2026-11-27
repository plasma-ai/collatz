"""First test of the suggested minimum-bank route from local residue laws.

These are CRT countermodels to a congruence-only inference. Except for the
separately marked controls they are NOT integer cycles and are never used as
counterexamples to a theorem whose hypothesis includes the edge equalities.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from checks import check

OUT = Path(__file__).resolve().parent.parent / 'output'


def v2(x):
    return (x & -x).bit_length() - 1


rows = []
for d in range(1, 7):
    Q = 3**d
    order = 2 * 3 ** (d - 1)
    log = {}
    r = 1
    for j in range(order):
        log[r] = j
        r = 2 * r % Q
    check(
        len(log) == 2 * 3 ** (d - 1) and r == 1,
        'len(log) == 2 * 3 ** (d - 1) and r == 1',
    )
    for h in range(1, 5):
        A = 1 << h
        m = -pow(Q, -1, A) % A
        while m % 3 == 0:
            m += A
        check(1 <= m < 3 * A and gcd(m, 6) == 1, '1 <= m < 3 * A and gcd(m, 6) == 1')
        K0 = v2(Q * m + 1)
        K1 = log[pow(m, -1, Q)]
        while h > K1:
            K1 += order
        L = 1 << K1 + 1
        a = pow(pow(2, K0, Q), -1, Q)
        b = ((1 << K1) - 1) * pow(Q, -1, L) % L
        n = a + Q * ((b - a) * pow(Q, -1, L) % L)
        check(
            gcd(n, 6) == 1 and h <= K0 and (h <= K1),
            'gcd(n, 6) == 1 and K0 >= h and (K1 >= h)',
        )
        check(v2(Q * n + 1) == K1, 'v2(Q * n + 1) == K1')
        check(pow(2, K0, Q) * n % Q == 1, 'pow(2, K0, Q) * n % Q == 1')
        check(pow(2, K1, Q) * m % Q == 1, 'pow(2, K1, Q) * m % Q == 1')
        actual = Q * m + 1 >> K0 == n and Q * n + 1 >> K1 == m
        rows.append(
            dict(
                d=d,
                h=h,
                Q=Q,
                m=m,
                K0=K0,
                K1=K1,
                n_bits=n.bit_length(),
                genuine_cycle=actual,
                n=n if n.bit_length() < 200 else None,
            )
        )
(OUT / 'local_residues.json').write_text(json.dumps(rows, indent=2) + '\n')
print(
    json.dumps(
        {
            'cases': len(rows),
            'genuine_controls': sum(x['genuine_cycle'] for x in rows),
            'examples': [x for x in rows if x['d'] == 2],
        }
    ),
    flush=True,
)
