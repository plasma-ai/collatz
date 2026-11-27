"""Finite normal form for deep H1 heads with bounded surplus odds.

For q<=Q and d>=3E+2Q all profitable heads pass the -1 reservoir.
The prehistory V first reaches -1, has rational starting value b0 of
3-power denominator at most 3**q, and has bounded odd/even counts.
This compiler tests every such V for the previously uncovered R words.
"""
from pathlib import Path
from collections import defaultdict, Counter
from fractions import Fraction as F
import json, sys
from .words import D1, info, follow
from .inverse import native_source, inverse

def prehistories(q, delta):
    emax = (3 ** q - 1).bit_length() - 1 - q - delta
    if emax < 0:
        return []
    hmax = (9 ** q - 1).bit_length() - 1 - q - 1 - 2 * delta
    out = [('', F(-1), 0, 0)]

    def visit(V, b, h, e):
        if h > hmax or e > emax or b.denominator > 3 ** q:
            return
        out.append((V, b, h, e))
        visit('0' + V, 2 * b, h, e + 1)
        visit('1' + V, (2 * b - 1) / 3, h + 1, e)
    if emax >= 1 and hmax >= 0:
        visit('0', F(-2), 0, 1)
    return out

def families(q, delta):
    rows = []
    for V, b0, h, e in prehistories(q, delta):
        exponent = q + e + delta
        p = F(2 ** exponent, 3 ** q)
        if p >= 1:
            continue
        z = b0 * 3 ** q
        if not z.denominator == 1:
            raise ValueError('Exact evidence obligation failed')
        residue = (-1 - int(z) * pow(2, -exponent, 3 ** q)) % 3 ** q
        x = b0
        for bit in V:
            if not (x.denominator % 2 and x.numerator * pow(x.denominator, -1, 2) % 2 == int(bit)):
                raise ValueError('Exact evidence obligation failed')
            x = (3 * x + 1) / 2 if bit == '1' else x / 2
        if not x == -1:
            raise ValueError('Exact evidence obligation failed')
        rows.append(dict(q=q, delta=delta, V=V, b0=str(b0), h=h, e=e, p=str(p), residue=residue))
    return rows

def mask(fam, Q):
    out = set()
    for f in fam:
        out.update(range(f['residue'], 3 ** Q, 3 ** f['q']))
    return out
