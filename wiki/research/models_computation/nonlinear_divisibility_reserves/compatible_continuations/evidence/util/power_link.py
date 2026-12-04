"""Exact all-height creation-domain identities and native Hensel witnesses."""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def v2(n):
    require(n > 0, 'valuation domain')
    return (n & -n).bit_length() - 1


def macro(m):
    require(m > 1 and m & 1, 'odd core')
    k = v2(m + 1)
    e = 3**k * ((m + 1) >> k) - 1
    a = v2(e)
    return e >> a, k, a


def exact_lift(K):
    # ord_(2^(K+3))(9)=2^K.  Lift the unique log of -7 one bit
    # at a time, and then choose the lift which FAILS at the next bit.
    s = 0
    for j in range(K):
        M = 1 << (j + 4)
        if (pow(9, s, M) + 7) % M:
            s += 1 << j
        require((pow(9, s, M) + 7) % M == 0, 'coherent logarithm lift')
    Mnext = 1 << (K + 4)
    if (pow(9, s, Mnext) + 7) % Mnext == 0:
        s += 1 << K
    require(s > 0 and s & 1, 'positive odd exponent')
    require(v2(9**s + 7) == K + 3, 'exact desired creation depth')
    return s


def run():
    rows = []
    for K in range(2, 13):
        s = exact_lift(K)
        k = 2 * s - 1
        m = (1 << k) - 1
        z = (3**k - 1) // 2
        v = (9**s - 1) // 8
        require(m % 3 and z % 3 and v % 3, 'native ternary units')
        require(macro(m) == (z, k, 1), 'first literal complete core')
        require(macro(z) == (v, 1, 1), 'second literal complete core')
        z2, k2, a2 = macro(v)
        require(k2 == K, 'regenerated odd creation')
        rows.append(
            {
                'K': K,
                's': s,
                'k': k,
                'h_m': m.bit_length(),
                'h_z': z.bit_length(),
                'h_v': v.bit_length(),
                'next_a': a2,
                'next_h': z2.bit_length(),
                'small_v': v if v < 10**20 else None,
            }
        )
    # Non-asymptotic identities across both valuation branches.
    for k in range(3, 1024, 2):
        r = v2(k + 1)
        z = (3**k - 1) // 2
        v = (3 ** (k + 1) - 1) >> (r + 2)
        require(macro(z) == (v, 1, r), 'LTE second-core identity')
        require(v < z, 'strict numerical descent of the second core')
        if r >= 2:
            require(v.bit_length() < z.bit_length(), 'binary-height descent')
    (OUT / 'power_link.json').write_text(json.dumps(rows, indent=2) + '\n')
    return rows
