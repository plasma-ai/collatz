"""Paid image propagation with explicit binary-index accounting."""

import json
from fractions import Fraction as F
from common import c, fast_lattice, lg2, check


def member(z, S):
    al, be, ga = S
    return z[0] % al == 0 and (z[1] - z[0] // al * be) % ga == 0


def index(B, S):
    d = abs(B[0][0] * B[1][1] - B[0][1] * B[1][0])
    ix = F(d, S[0] * S[2])
    check(
        ix.denominator == 1 and c.odd(ix.numerator) == 1, 'pure binary inherited index'
    )
    return c.v2(ix.numerator)


def half_step(B, S, Q):
    candidates = []
    for i, j in ((1, 0), (0, 1), (1, 1)):
        z = [i * B[0][k] + j * B[1][k] for k in range(2)]
        if any((x % 2 for x in z)):
            continue
        z = [x // 2 for x in z]
        if not member(z, S):
            continue
        bs = [z, B[1]] if i else [B[0], z]
        bs = c.gauss(bs, Q)
        candidates.append((c.quadratic(bs[1], bs[1], Q), bs))
    check(candidates, 'nontrivial binary over-lattice has a halving generator')
    return min(candidates, key=lambda r: r[0])[1]


def run(f, J, ns, label, a=3, Y=0):
    states = {}
    prev = None
    for n in ns:
        if not c.hankel(f, n):
            continue
        _, _, Q, S = fast_lattice(f, n, a)
        full = c.gauss([[S[0], S[1]], [0, S[2]]], Q)
        full2 = c.quadratic(full[1], full[1], Q)
        base = a**n * 2 ** J[n - 1]
        rate = lambda q: (lg2(q) / 2 - lg2(base)) / n
        good = lambda q: q**5 <= base**10 * 2 ** (4 * n)
        if prev is None:
            states = {k: full for k in ('none', 'two', 'two_per_order', 'full')}
            prev = n
            continue
        r = n - prev
        row = dict(
            label=label,
            n=n,
            previous=prev,
            full_rate=rate(full2),
            full_pass=good(full2),
        )
        for mode, B in list(states.items()):
            moved = []
            exps = []
            for z in B:
                e = 0
                while not member([x * 2**e for x in z], S):
                    e += 1
                moved.append([x * 2**e for x in z])
                exps.append(e)
            B = c.gauss(moved, Q)
            ix = index(B, S)
            cap = {'none': 0, 'two': 2, 'two_per_order': 2 * r, 'full': ix}[mode]
            paid = min(ix, cap)
            for j in range(paid):
                B = half_step(B, S, Q)
            check(
                index(B, S) == ix - paid,
                'each paid half removes precisely one binary factor',
            )
            value = c.quadratic(B[1], B[1], Q)
            check(value >= full2, 'inherited basis gives upper bound')
            if mode == 'full':
                check(value == full2, 'complete enlargement recovers target lattice')
            states[mode] = B
            first = c.quadratic(B[0], B[0], Q)
            area2 = abs(B[0][0] * B[1][1] - B[0][1] * B[1][0]) ** 2 * c.fq(Q.det())
            sine2 = area2 / (first * value)
            check(F(3, 4) <= sine2 <= 1, 'Gauss angle bound')
            row[mode] = dict(
                rate=rate(value),
                passes=good(value),
                index_left=ix - paid,
                spent=paid,
                binary_factors=exps,
                area_rate=(lg2(area2) / 2 - 2 * lg2(base)) / n,
                imbalance_rate=lg2(value / first) / (2 * n),
                root_first=Y * B[0][0] + B[0][1] == 0,
            )
        print(json.dumps(row), flush=True)
        prev = n
