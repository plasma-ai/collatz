"""Exact author certificate; domain and proof bridge are on the owning pages."""

from .checks import require
from fractions import Fraction as F
from pathlib import Path
import json
from .macro_test import source, decode, N, ZMIN, T

L = 16628004660076039
d = 15617223649253376
MU = F(L, d) * F(93312, 13)
H = F(L, d) * F(319, 13) + F(37416555208575395, d)
G = F(L, d) * F(319, 13) + F(20227532542445987, d)


def row(nu, pat):
    n, E, C = source(pat)
    mod = 2 ** (E + 8)
    r = -C * pow(3**n, -1, mod) % mod
    y = MU * r + nu
    if y.denominator % 2 == 0:
        return {'reason': 'input_not_2adic_integer'}
    yy = y.numerator * pow(y.denominator, -1, 2 ** (E + 1)) % 2 ** (E + 1)
    w = decode(yy, E, n)
    if w is None:
        return {'reason': 'type_mismatch'}
    nu2 = (3**n * nu + N(w) - MU * C) / 2**E
    a, b = (MU, nu)
    lines = []
    for e in w:
        a, b = (3 * a, 3 * b + 1)
        lines.append((a, b))
        a, b = (a / 2**e, b / 2**e)
    safe = all((T[0] - a >= 0 and (T[0] - a) * ZMIN + T[1] - b > 0 for a, b in lines))
    return {
        'reason': 'matched',
        'nu': str(nu2),
        'word': ' '.join(map(str, w)),
        'safe_at_peak': safe,
        'max_slope': str(max((a for a, b in lines))),
    }


def main():
    results = []
    states = {'H': H, 'G': G}
    for state, nu in states.items():
        rows = []
        for r in range(1, 65):
            rr = row(nu, 'P' * r + 'Q')
            rr['r'] = r
            if rr['reason'] == 'matched':
                nxt = {str(j): row(F(rr['nu']), 'P' * j + 'Q') for j in range(1, 5)}
                rr['exits'] = nxt
            rows.append(rr)
        results.append({'input': state, 'rows': rows})
        print(
            state,
            [
                (r['r'], r['reason'], r.get('nu'), r.get('safe_at_peak'))
                for r in rows[:12]
            ],
            flush=True,
        )
