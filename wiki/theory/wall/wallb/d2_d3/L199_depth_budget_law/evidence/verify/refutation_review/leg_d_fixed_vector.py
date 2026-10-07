#!/usr/bin/env python3
"""Leg D of the L199 refutation review: one window datum at every scale.

Exact integer arithmetic only. This leg is the witness for finding 4
of the report (the Scope sentence "at c = 1 the window length is tied
to the scale, so no fixed increment vector is realized at arbitrarily
large starts at all").

Family. For odd j >= 3 let x0(j) = (2^(j+2) - 2)/3. Then x0 is even,
x0/2 = (2^(j+1) - 1)/3 is odd, T(x0/2) = 2^j, and j - 2 halvings end
at 4; x0 lies in [2^j, 2^(j+1)), so the c = 1 horizon window from x0
has length k0 = j and endpoint 4. The window increment data in the
sense of the L195 setting (odd-step count o; D_u = nu2(u(x_k)) -
nu2(u(x_0)) for u in U_PRIMARY = {x, x+1, x-1, x+3, 3x+1}; endpoint
residues h0, h1 mod 2^m with m = 4; remainder cp with
2^k x_k = 3^o x_0 + cp) are the same for every odd j:
o = 1, D = (1, 0, 0, 0, 0), h0 = 10, h1 = 4, cp = 2.
Only the window length k0 = j (and the start) changes.

Run from the repository root (seconds):
    uv run --no-sync python \
      wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/leg_d_fixed_vector.py
"""

import sys

from tools import Checker

U_PRIMARY = (
    ('x', lambda x: x),
    ('x+1', lambda x: x + 1),
    ('x-1', lambda x: x - 1),
    ('x+3', lambda x: x + 3),
    ('3x+1', lambda x: 3 * x + 1),
)


def nu2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def data(x0, m=4):
    k = x0.bit_length() - 1
    x, o = x0, 0
    for _ in range(k):
        o += x % 2
        x = step(x)
    cp = (1 << k) * x - 3 ** o * x0
    D = tuple(nu2(u(x)) - nu2(u(x0)) for _, u in U_PRIMARY)
    return k, (o, D, x0 % (1 << m), x % (1 << m), cp)


def main():
    checker = Checker()
    vectors = set()
    ks = []
    ok = True
    for j in range(3, 402, 2):
        x0 = ((1 << (j + 2)) - 2) // 3
        k, vec = data(x0)
        ok = ok and k == j
        ks.append(k)
        vectors.add(vec)
    print(f'  distinct data vectors over odd j = 3..401: {sorted(vectors)}')
    checker.check('x0(j) = (2^(j+2) - 2)/3 has c = 1 window k0 = j for every '
                  'odd j = 3..401 (starts up to 2^402)', ok)
    checker.check('one fixed datum (o, D, h0, h1, cp) = (1, (1, 0, 0, 0, 0), '
                  '10, 4, 2) is realized at all 200 scales',
                  vectors == {(1, (1, 0, 0, 0, 0), 10, 4, 2)})
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
