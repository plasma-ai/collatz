"""Exact formal annular image module with integral coefficient lifts.

No closing relation is used in constructing this module.  Integer column
operations give a basis of the actual image, including ranks zero and one.
The scale clearing the two formal rows has only powers of two in its
denominator.  Computation is author evidence, not a uniform strict selector.
"""

from fractions import Fraction as F
from math import gcd, lcm
from .formal_quotient import matrix, image, data, need, strip, norm, canonical
from .cross_block import (
    bezout,
    reconstruct,
    controls,
    combine,
    value,
    QUADS,
    zero_vector,
)


def lincomb(a, b, p, q):
    return {
        i: z for i in a.keys() | b.keys() if (z := (p * a.get(i, 0) + q * b.get(i, 0)))
    }


def kernel_basis(ls):
    if len(set(ls)) == 1:
        return [{0: -1, i: 1} for i in range(1, len(ls))]
    p, q = (ls.index(1), ls.index(2))
    return [
        {j: z for j, z in {p: 2 - ls[k], q: ls[k] - 1, k: -1}.items() if z}
        for k in range(len(ls))
        if k not in (p, q)
    ]


def column_basis(columns):
    """Unimodular integer column operations, retaining each output lift."""
    cols = [list(c) for c in columns]
    lifts = [{i: 1} for i in range(len(cols))]
    rank = 0
    rows = []
    for row in range(len(cols[0]) if cols else 0):
        pivot = next((j for j in range(rank, len(cols)) if cols[j][row]), None)
        if pivot is None:
            continue
        cols[rank], cols[pivot] = (cols[pivot], cols[rank])
        lifts[rank], lifts[pivot] = (lifts[pivot], lifts[rank])
        for j in range(rank + 1, len(cols)):
            b = cols[j][row]
            if not b:
                continue
            a = cols[rank][row]
            g, s, t = bezout(a, b)
            old, other = (cols[rank], cols[j])
            old_lift, other_lift = (lifts[rank], lifts[j])
            cols[rank] = [s * x + t * y for x, y in zip(old, other)]
            cols[j] = [-(b // g) * x + a // g * y for x, y in zip(old, other)]
            lifts[rank] = lincomb(old_lift, other_lift, s, t)
            lifts[j] = lincomb(old_lift, other_lift, -b // g, a // g)
        if cols[rank][row] < 0:
            cols[rank] = [-z for z in cols[rank]]
            lifts[rank] = {i: -z for i, z in lifts[rank].items()}
        rows.append(row)
        rank += 1
    for j in reversed(range(rank)):
        row = rows[j]
        for k in range(j):
            q = cols[k][row] // cols[j][row]
            if q:
                cols[k] = [x - q * y for x, y in zip(cols[k], cols[j])]
                lifts[k] = lincomb(lifts[k], lifts[j], 1, -q)
    need(all((not any(c) for c in cols[rank:])), 'remaining column images vanish')
    for col, lift in zip(cols[:rank], lifts[:rank]):
        need(
            all(
                (
                    sum((v * columns[j][i] for j, v in lift.items())) == col[i]
                    for i in range(len(col))
                )
            ),
            'unimodular lift reconstructs basis image',
        )
    return (cols[:rank], lifts[:rank], rows)


class Module:
    def __init__(self, w, ls, q=3, c=1):
        self.columns, self.seam = matrix(w, ls, q, c)
        self.kernel = kernel_basis(ls)
        forms = [image(k, self.columns)[2:] for k in self.kernel]
        self.scale = [
            lcm(*(f[i].denominator for f in forms)) if forms else 1 for i in range(2)
        ]
        need(
            all((strip(s) == 1 for s in self.scale)),
            'formal rows use only unit clearing',
        )
        ints = [[int(f[i] * self.scale[i]) for i in range(2)] for f in forms]
        self.basis, lifts, self.rows = column_basis(ints)
        self.lifts = []
        for lift in lifts:
            actual = {}
            for j, v in lift.items():
                actual = combine(actual, self.kernel[j], v)
            self.lifts.append(actual)
        self.rank = len(self.basis)
        self.max_lift_bits = max(
            (abs(v).bit_length() for lift in self.lifts for v in lift.values()),
            default=0,
        )
        for form in forms:
            coords = self.coordinates(form)
            need(
                all((v.denominator == 1 for v in coords)),
                'all generators have integer basis coordinates',
            )

    def coordinates(self, form):
        rhs = [F(v) * s for v, s in zip(form, self.scale)]
        if not self.rank:
            need(rhs == [0, 0], 'rank zero image')
            return []
        out = []
        for j, row in enumerate(self.rows):
            out.append(
                (rhs[row] - sum((out[k] * self.basis[k][row] for k in range(j))))
                / self.basis[j][row]
            )
        need(
            all(
                (
                    sum((v * self.basis[j][i] for j, v in enumerate(out))) == rhs[i]
                    for i in range(2)
                )
            ),
            'coordinates reproduce both affine coefficients',
        )
        return out

    def project(self, c):
        im = image(c, self.columns)
        need(im[:2] == [0, 0], 'input lies in the annular kernel')
        coords = self.coordinates(im[2:])
        scale = lcm(*(v.denominator for v in coords)) if coords else 1
        need(strip(scale) == 1, 'representative clears only unit denominators')
        ints = [int(v * scale) for v in coords]
        g = gcd(*ints) if ints else 0
        actual = {}
        for z, lift in zip(ints, self.lifts):
            actual = combine(actual, lift, z)
        need(
            (gcd(*actual.values()) if actual else 0) == g,
            'coordinate content equals actual coefficient content',
        )
        need(
            image(actual, self.columns) == [scale * z for z in im],
            'formal representative identity',
        )
        primitive = {i: z // g for i, z in actual.items()} if g else {}
        return (
            primitive,
            {
                'rank': self.rank,
                'scale': scale,
                'content': str(g),
                'nonunit_content': str(strip(g)) if g else '0',
                'max_lift_bits': self.max_lift_bits,
                'coordinates': [str(z) for z in ints],
            },
        )


def pack(w, q=3, c=1):
    xs, d, ns = reconstruct(w, q, c)
    H = max(((n // d).bit_length() - 1 for n in ns))
    ls = [1 << H - ((n // d).bit_length() - 1) for n in ns]
    return (w, d, ns, None, ls, [n * l for n, l in zip(ns, ls)])


def run():
    out = []
    for name in ('W1', 'W2'):
        w, d, ns, ts, ls, un = data(name)
        module = Module(w, ls)
        cases = (
            {'unit': {1: 3, 2: 1, 3: -4}, 'strict': {0: 3, 1: -7, 2: -2, 5: 6}}
            if name == 'W1'
            else {
                'C2': {1: -3, 7: 29, 9: 1, 12: -61, 16: 34},
                'D': {1: 3, 7: -29, 9: 4, 12: 40, 16: -34, 25: 16},
            }
        )
        if name == 'W1':
            pad = {i: 6**747 * z for i, z in cases['unit'].items()}
            for quad in QUADS:
                pad = combine(pad, zero_vector(quad, ls, un))
            cases['padded'] = pad
        rows = {}
        for label, C in cases.items():
            rep, rec = module.project(C)
            z = value(rep, un)
            rec['norm'] = str(norm(F(z, d))) if z else 'zero'
            rows[label] = rec
        need(
            rows['unit']['norm'] == rows['padded']['norm']
            if name == 'W1'
            else F(rows['D']['norm']) < 1,
            'held normal-form outcomes retained',
        )
        out.append({'word': name, 'rank': module.rank, 'cases': rows})
    for w in ([1] * 4 + [4], [1] * 3 + [4] + [1] * 5 + [4]):
        w, d, ns, _, ls, un = pack(w)
        module = Module(w, ls)
        for C in module.kernel:
            module.project(C)
        out.append({'word': w, 'rank': module.rank, 'denominator': d})
    for ctl in controls():
        q, c, w = (ctl['q'], ctl['c'], ctl['word'])
        w, d, ns, _, ls, un = pack(w, q, c)
        module = Module(w, ls, q, c)
        for C in module.kernel:
            rep, rec = module.project(C)
            z = value(rep, un)
            need(not z or norm(F(z, d)) >= 1, 'integer control remains noncertifying')
        out.append({'q': q, 'c': c, 'seed': ctl['seed'], 'rank': module.rank})
    return out
