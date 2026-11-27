"""Fraction-free two-row polynomial normal form of an actual reset source.

Rows (A,B) satisfy B Phi-A=0 modulo z^L. Primitive division is recorded
after every cancellation. The rows span over Q[z], not necessarily Z[z].
"""

from checks import require
import json
from math import gcd
from pathlib import Path
from flint import fmpz_poly
from source import check, pair_record, reset_source


def position(row):
    return max(((p.degree(), i) for i, p in enumerate(row)))


def primitive(row):
    g = gcd(*(int(c) for p in row for c in p))
    check(bool(g), 'nonzero polynomial module row')
    return ([fmpz_poly([int(c) // g for c in p]) for p in row], g)


def normal(c, L):
    zL = fmpz_poly([0] * L + [1])
    rows = [[zL, fmpz_poly([])], [fmpz_poly(c[:L]), fmpz_poly([1])]]
    events = []
    while position(rows[0])[1] == position(rows[1])[1]:
        hi, lo = sorted(range(2), key=lambda i: position(rows[i]), reverse=True)
        deg, pos = position(rows[hi])
        deglo, _ = position(rows[lo])
        shift = deg - deglo
        a = int(rows[hi][pos][deg])
        b = int(rows[lo][pos][deglo])
        mon = fmpz_poly([0] * shift + [1])
        new = [b * rows[hi][j] - a * mon * rows[lo][j] for j in range(2)]
        rows[hi], content = primitive(new)
        check(position(rows[hi]) < (deg, pos), 'degree-pivot decreases')
        events.append(
            dict(
                shift=shift,
                left_pivot=a,
                right_pivot=b,
                content=content,
                result_degree=position(rows[hi])[0],
            )
        )
    determinant = rows[0][0] * rows[1][1] - rows[1][0] * rows[0][1]
    check(
        determinant.degree() == L and all((determinant[i] == 0 for i in range(L))),
        'full polynomial determinant retains the contact monomial',
    )
    check(sum((position(row)[0] for row in rows)) == L, 'predictable degree sum')
    return (rows, events, str(determinant[L]))


def run(kind, h, D, L):
    c = reset_source(kind, h, 1, L + 2 * D + 100)
    base, events, det = normal(c, L)
    degrees = [position(row)[0] for row in base]
    out = dict(
        kind=kind,
        h=h,
        D=D,
        L=L,
        degrees=degrees,
        steps=len(events),
        max_pivot_bits=max(
            (
                max(abs(e['left_pivot']), abs(e['right_pivot'])).bit_length()
                for e in events
            )
        ),
        max_content_bits=max((e['content'].bit_length() for e in events)),
        determinant_scalar=det,
    )
    if max(degrees) <= D:
        records = []
        for A, B in base:
            record = pair_record(list(map(int, B)) + [0] * (D + 1 - len(B)), c, D, L, 1)
            check(
                record['A'] == list(map(int, A)) + [0] * (D + 1 - len(A)),
                'normal row equals actual truncated product',
            )
            records.append(record)
        out.update(rows=records, margin=min((r['paid_margin'] for r in records)))
    else:
        out['margin'] = None
    out['events'] = events
    return out
