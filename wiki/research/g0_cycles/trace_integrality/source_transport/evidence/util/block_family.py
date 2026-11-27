"""Infinite fully shared window obstruction: exact retained instances.

e=(1,1,1,1,2,4,3)^r with a single 4 replaced by 8, r=5 mod 140.
K=7r, A=13r+4 are coprime, v5(D)=1, and every source carry is
0 mod 5. Clearing its reduced denominator gives one primitive positive
integer 3x+b source with 5 not dividing b. No (3,5) word is integral.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from .common import carry, comps, need

HERE = Path(__file__).resolve().parents[1] / 'output'


def main():
    target_residues = [(v, carry(v, 3) % 5) for v in comps(5, 3)]
    need(all(r for _, r in target_residues), 'all six target words fail at five')
    base = (1, 1, 1, 1, 2, 4, 3)
    out = []
    for r in (5, 145, 285):
        e = list(base * r)
        e[5] = 8
        e = tuple(e)
        K = len(e)
        A = sum(e)
        D = 2**A - 3**K
        rho = carry(e, 3)
        E = gcd(D, rho)
        b = D // E
        need(gcd(K, A) == 1 and A < 2 * K and D > 0, 'coprime positive count cell')
        need(e.count(8) == 1, 'primitive word by unique marker')
        need(D % 25 == 5 and rho % 5 == 0 and b % 5 != 0, 'full shared power of five')
        x = rho // E
        start = x
        mn = mx = x
        S = 0
        a = []
        for v in e:
            a.append(pow(2, S, 5) * pow(3, -len(a) - 1, 5) % 5)
            N = 3 * x + b
            need(N % (1 << v) == 0, 'literal row divisibility')
            y = N >> v
            need(x > 0 and x % 2 and y > 0 and y % 2, 'positive exact valuations')
            mn = min(mn, y)
            mx = max(mx, y)
            x = y
            S += v
        need(x == start, 'one complete source closes')
        zeros = admissible = 0
        for u in range(K):
            B = sum(a[(u + j) % K] for j in range(3)) % 5
            k = 5 - e[u] - e[(u + 1) % K]
            zeros += B == 0
            admissible += k >= 1
            need(B != 0 or k <= 0, 'every zero block has inadmissible closing exponent')
        need(
            zeros == 2 * r and sum(a) % 5 == 0,
            'whole-source vanishing with false local supplier',
        )
        out.append(
            dict(
                r=r,
                K=K,
                A=A,
                D_mod25=D % 25,
                E_mod5=E % 5,
                b_mod5=b % 5,
                zero_blocks=zeros,
                admissible_phases=admissible,
                source_min_bits=mn.bit_length(),
                source_max_bits=mx.bit_length(),
            )
        )
    (HERE / 'block_family.json').write_text(
        json.dumps(dict(target_residues=target_residues, tests=out), indent=1) + '\n'
    )
    print(json.dumps(out), flush=True)


if __name__ == '__main__':
    main()
