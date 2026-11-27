"""Whole-cycle Bezout arc selectors and their exact power-row obstruction."""

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from .first_tests import literal, need

ROOT = Path(__file__).resolve().parents[1] / 'output'


def product(values):
    p = Fraction(1)
    for v in values:
        p *= v
    return p


def test(name, rows, m, c, offset=None):
    # For the rational unit fixture, clear states and use offset 47 only in
    # the source equations; every generated row still has offset c=+/-1.
    source_c = c if offset is None else offset
    ns = [n for n, e, y in rows]
    aa = [e for n, e, y in rows]
    k = len(ns)
    A = sum(aa)
    rs = [Fraction(m * n + source_c, m * n) for n in ns]
    need(product(rs) == Fraction(2**A, m**k), (name, 'closure'))
    records = []
    for ell in range(1, k):
        if gcd(ell, k) != 1:
            continue
        d0 = pow(ell, -1, k)
        for q in range(-2, 3):
            d = d0 + q * k
            if d in (0, 1, -1):
                continue
            b = (1 - d * ell) // k
            need(b * k + d * ell == 1, 'weight')
            for start in range(k):
                inds = [(start + t) % k for t in range(ell)]
                end = (start + ell) % k
                h = [b + (d if i in inds else 0) for i in range(k)]
                E = sum(hh * e for hh, e in zip(h, aa))
                B = sum(aa[i] for i in inds)
                need(E == b * A + d * B, 'dyadic total')
                R = product(r**hh for r, hh in zip(rs, h))
                closed = (
                    Fraction(2) ** E / Fraction(m) * Fraction(ns[end], ns[start]) ** d
                )
                need(R == closed, (name, h, 'selector identity'))
                common = gcd(ns[start], ns[end])
                U, V = ns[start] // common, ns[end] // common
                if d < 0:
                    U, V = V, U
                p = abs(d)
                candidate = None
                K = None
                if E > 0:
                    K = 2**E * V**p - m * U**p
                    if K == c:
                        candidate = [U**p, E, V**p]
                        need(
                            m * candidate[0] + c == 2**E * candidate[2],
                            'literal target',
                        )
                    # Coprimality makes K=+/-1 necessary and sufficient.
                    n = None if R == 1 else Fraction(c, m) / (R - 1)
                    actual = n is not None and n > 0 and n.denominator == 1
                    need(actual == (candidate is not None), (name, h, 'acceptance'))
                    if candidate and p % 2 == 0:
                        if (m, c) == (3, 1):
                            need(E == 2, 'positive square exponent')
                        if (m, c) == (3, -1):
                            need(E == 1, 'negative square exponent')
                        need((m, c) != (5, 1), 'multiplier five square impossibility')
                records.append(
                    dict(
                        ell=ell,
                        d=d,
                        b=b,
                        start=start,
                        end=end,
                        E=E,
                        U=U,
                        V=V,
                        gcd=common,
                        K=K,
                        accepted=candidate,
                    )
                )
    hits = [r for r in records if r['accepted']]
    near = [r for r in records if r['E'] > 0 and abs(r['d']) == 2]
    print(
        name,
        'selectors',
        len(records),
        'accepted',
        len(hits),
        'square',
        len(near),
        flush=True,
    )
    return dict(
        rows=rows,
        m=m,
        unit_offset=c,
        source_offset=source_c,
        selectors=len(records),
        accepted=hits,
        square_tests=near,
        min_abs_gap=min(
            (abs(r['K']) for r in records if r['K'] is not None), default=None
        ),
    )


def main():
    out = {}
    for name, n, m, c in [
        ('T1', 1, 3, 1),
        ('M5', 5, 3, -1),
        ('M17', 17, 3, -1),
        ('F13', 13, 5, 1),
        ('F17', 17, 5, 1),
        ('F1', 1, 5, 1),
    ]:
        out[name] = test(name, literal(n, m, c), m, c)
    out['R47'] = test('R47', literal(65, 3, 47), 3, 1, offset=47)
    # Same selector on a path has an unavoidable boundary factor.
    rows = literal(143, length=5)
    ns = [n for n, e, y in rows] + [rows[-1][2]]
    rs = [Fraction(3 * n + 1, 3 * n) for n, e, y in rows]
    ell = 3
    d = 2
    b = -1
    h = [1, 1, 1, -1, -1]
    E = sum(z * e for z, (_, e, _) in zip(h, rows))
    R = product(r**z for r, z in zip(rs, h))
    predicted = Fraction(2) ** E / 3 * Fraction(ns[ell], ns[0]) ** d
    boundary = Fraction(ns[-1], ns[0]) ** b
    need(R == predicted * boundary and R != predicted, 'path boundary correction')
    out['path_boundary'] = dict(
        states=ns,
        h=h,
        E=E,
        actual=str(R),
        omitted_boundary_prediction=str(predicted),
        boundary=str(boundary),
    )
    (ROOT / 'arc_powers.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
