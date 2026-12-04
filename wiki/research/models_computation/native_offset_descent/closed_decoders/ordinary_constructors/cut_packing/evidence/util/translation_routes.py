"""Restricted finite certificate test; it does not exclude actual ordinary source-dependent routes."""

from .checks import require
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from .controls import A, B, affine
from .macro_test import decode


def row(pat, d):
    w = tuple((e for s in pat for e in (A if s == 'A' else B)))
    n, E = (len(w), sum(w))
    a, b, _ = affine(w)
    mod = 2 ** (E + 1)
    ns = int(b * 2**E)
    r = (2**E - ns) * pow(3**n, -1, mod) % mod
    t = decode((r - d) % mod, E, n)
    if t is None:
        return None
    at, bt, ls = affine(t)
    d2 = a * d + b - bt
    require(at == a and d2.denominator == 1, 'at == a and d2.denominator == 1')
    return dict(
        source=pat,
        d_in=d,
        d_out=int(d2),
        target=list(t),
        target_max_leading=str(max((u for u, v in ls))),
        source_slope=str(a),
        source_offset=str(b),
    )


def run():
    found = []
    for d in (120, 98):
        for l in range(1, 5):
            for pat in map(''.join, product('AB', repeat=l)):
                r = row(pat, d)
                if r is not None:
                    found.append(r)
    frontier = {(98, 'A')}
    terminal = []
    for depth in range(1, 9):
        nxt = set()
        for d, path in frontier:
            for letter in 'AB':
                r = row(letter, d)
                if r is not None and 0 < r['d_out'] <= 10000:
                    nxt.add((r['d_out'], path + letter))
                    if r['d_out'] == 120:
                        terminal.append((path + letter, 120))
        frontier = nxt
        if not frontier:
            break
    require(
        not any(row['d_in'] == 98 for row in found),
        'offset98 has no same-type block of length1 through4',
    )
    require(
        not terminal and not frontier,
        'matched letter continuation ends without return120',
    )
    out = dict(
        rows=found,
        letter_follow_depth=depth,
        remaining=sorted(frontier),
        returns_to_120=terminal,
        scope='row existence only after the first A; no whole-period or global-height conclusion',
    )
    for r in found:
        print(r['d_in'], r['source'], r['d_out'])
    print('letter follow:', depth, len(frontier), 'returns', terminal)
