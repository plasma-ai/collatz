"""Exact period-tripling identity and charge-minimal cuts.

This is a native-offset witness, not an ordinary positive cycle.  All
affine calculations use the ordinary branches (3*x+1)/2**a; multiplying
coordinates and translations by d gives the native-offset version.
"""

from storage import output_path
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json
import sys
from finite_cover import carry, det


def affine(w):
    return (Q(3 ** len(w), 2 ** sum(w)), Q(carry(w), 2 ** sum(w)))


def compose(f, g):
    a, b = f
    c, d = g
    return (a * c, a * d + b)


def inverse(f):
    a, b = f
    return (1 / a, -b / a)


def run():
    u = (1, 1, 1, 1, 4)
    v = (1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5)
    if any(v == v[:d] * (len(v) // d) for d in range(1, len(v)) if len(v) % d == 0):
        raise RuntimeError('Target word must have primitive period fifteen')
    H = (Q(1, 16), Q(145, 16))
    if not Q(carry(u), det(u)) == Q(211, 13):
        raise RuntimeError('Requirement failed: Q(carry(u), det(u)) == Q(211, 13)')
    if not Q(carry(v), det(v)) == Q(131, 13):
        raise RuntimeError('Requirement failed: Q(carry(v), det(v)) == Q(131, 13)')
    if not compose(affine(v), H) == compose(H, affine(u * 3)):
        raise RuntimeError(
            'Requirement failed: compose(affine(v), H) == compose(H, affine(u * 3))'
        )
    if not H[0] * Q(211, 13) + H[1] == Q(131, 13):
        raise RuntimeError('Requirement failed: H[0] * Q(211, 13) + H[1] == Q(131, 13)')
    if not (1 - H[0]) * 17 - H[1] > 0:
        raise RuntimeError('Requirement failed: (1 - H[0]) * 17 - H[1] > 0')
    rows = []
    best = 100
    for b, c in combinations(range(1, len(v)), 2):
        parts = [v[:b], v[b:c], v[c:]]
        charges = [(len(p) - len(u), sum(p) - sum(u)) for p in parts]
        cost = max((abs(t) for ch in charges for t in ch))
        if cost > best:
            continue
        if cost < best:
            rows = []
            best = cost
        hs = [H]
        for p in parts:
            hs.append(compose(compose(affine(p), hs[-1]), inverse(affine(u))))
        if not hs[-1] == H:
            raise RuntimeError('Requirement failed: hs[-1] == H')
        rows.append(
            dict(parts=parts, charges=charges, states=[[str(x) for x in h] for h in hs])
        )
    if not best == 2:
        raise RuntimeError('Requirement failed: best == 2')
    for row in rows:
        for h in row['states']:
            lam, mu = map(Q, h)
            z = lam * Q(211, 13) + mu
            if not (z.numerator % 2 and z.denominator % 2):
                raise RuntimeError(
                    'Requirement failed: z.numerator % 2 and z.denominator % 2'
                )
    out = dict(
        source=u,
        target=v,
        H=[str(x) for x in H],
        source_fixed_point='211/13',
        target_fixed_point='131/13',
        minimum_dip_threshold='29/3',
        minimum_local_charge=best,
        cuts=rows,
    )
    path = output_path('period_tripling.json')
    path.write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out), flush=True)
    return out


if __name__ == '__main__':
    run()
