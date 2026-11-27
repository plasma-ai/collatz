"""Explicit pole-product source denominators: a failed paid-height repair."""

from checks import require
import json
from pathlib import Path
from flint import fmpz_poly
from source import reset_source, pair_record


def run(h, kind, r):
    B = fmpz_poly([1])
    for k in range(2, 2 + r):
        exponent = k if kind == 'pole' else h * k
        num = 2 if kind == 'pole' else 2**h
        B *= fmpz_poly([1] + [0] * (exponent - 1) + [-num])
    b = list(map(int, B))
    D = B.degree()
    c = reset_source('ramp', h, 1, 6 * D + 100)
    coeff = list(map(int, B * fmpz_poly(c)))
    found = []
    for deg in range(D, 2 * D + 1):
        L = next((i for i in range(deg + 1, len(coeff)) if coeff[i]))
        rec = pair_record(b + [0] * (deg - D), c, deg, L, 1)
        if not rec['zero_image'] and rec['image'][0] * rec['image'][1] >= 0:
            found.append((rec['paid_margin'], deg, L, rec))
    if not found:
        return dict(h=h, kind=kind, r=r, positive_pair=False)
    margin, deg, L, rec = max(found, key=lambda z: z[0])
    return dict(
        h=h,
        kind=kind,
        r=r,
        D=deg,
        L=L,
        margin=margin,
        guaranteed=rec['V'],
        cost=rec['cost_bits'],
    )
