"""Exact author certificate; domain and proof bridge are on the owning pages."""

from .checks import require
from fractions import Fraction as F
from pathlib import Path
import json
from .macro_test import P, Q, decode, N, ZMIN


def nt(word):
    return (len(word), sum(word), N(word))


def decode_num(n, E, num):
    if num.denominator != 1 or num <= 0:
        return None
    num = int(num)
    mod = 2 ** (E + 1)
    y = num * pow(2**E - 3**n, -1, mod) % mod
    w = decode(y, E, n)
    return w if w is not None and N(w) == num else None


def inspect(lam, hi, ho, r):
    n, E, ns = nt(P * r + Q)
    num = 2**E * ho - 3**n * hi + lam * ns
    w = decode_num(n, E, num)
    out = {
        'r': r,
        'candidate_integral': num.denominator == 1,
        'denominator': str(num.denominator),
        'positive': num > 0,
        'decoded': w is not None,
    }
    if w is None:
        return out
    a, b = (lam, hi)
    ls = []
    for e in w:
        a, b = (3 * a, 3 * b + 1)
        ls.append((a, b))
        a, b = (a / 2**e, b / 2**e)
    X = F(93312 * ZMIN + 319, 13)
    T0, T1 = (F(16, 3), F(-4, 3))
    safe = all((T0 - aa >= 0 and (T0 - aa) * X + T1 - bb > 0 for aa, bb in ls))
    out.update(
        word=''.join(map(str, w)),
        max_slope=str(max((a for a, b in ls))),
        strictly_below_original_peak=safe,
        excess_slope=str(max((a - T0 for a, b in ls))),
    )
    return out


def main():
    L = 16628004660076039
    d = 15617223649253376
    constructors = {
        'L9716': (
            F(777397, 629856),
            {'H': F(-1294807, 629856), 'G': F(-1901335, 629856)},
        ),
        'L9717': (
            F(L, d),
            {'H': F(37416555208575395, d), 'G': F(20227532542445987, d)},
        ),
    }
    results = []
    for name, (lam, states) in constructors.items():
        for si, hi in states.items():
            for so, ho in states.items():
                rows = [inspect(lam, hi, ho, r) for r in range(1, 65)]
                results.append(
                    {'constructor': name, 'input': si, 'output': so, 'rows': rows}
                )
                print(
                    name,
                    si,
                    so,
                    'integral',
                    [x['r'] for x in rows if x['candidate_integral']],
                    'decoded',
                    [x['r'] for x in rows if x['decoded']],
                    'safe',
                    [x['r'] for x in rows if x.get('strictly_below_original_peak')],
                    flush=True,
                )
