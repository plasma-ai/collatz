"""Exact symbolic certificate of a terminal family from y=16z+27.

Only the retained literal exponent prefix is input; graph reachability is not
trusted or imported. Checks remain active under python -O.
"""

from pathlib import Path
from fractions import Fraction as F
from math import lcm
import json

ROOT = Path(__file__).resolve().parents[1] / 'assets'

from .checks import require


def v2(x):
    x = F(x)
    if not x:
        raise ValueError('valuation of zero')

    def vi(n):
        return (abs(n) & -abs(n)).bit_length() - 1

    return vi(x.numerator) - vi(x.denominator)


def scale(p, a, b=0):
    return a * p[0], a * p[1] + b


def value(p, T):
    return p[0] * T + p[1]


def pos(p):
    require(p[0] >= 0 and value(p, 2**1000) > 0, 'positive affine ray')


def native(p, e, Jfloor=1000):
    require(p[1] != 0 and v2(p[1]) == e, 'native constant valuation')
    require(Jfloor + v2(p[0]) > e, 'higher valuation of variable term')


def run():
    fixture = json.loads((ROOT / 'fixed_entry_terminal_witness.json').read_text())
    w = tuple(fixture['target_prefix'])
    require(fixture['seed'] == [4, 27], 'fixed source entry')
    t = len(w) + 1
    B = sum(w)
    C = 27
    A = 0
    for e in w:
        C = 3 * C + 2**A
        A += e
    C = 3 * C + 2**A
    require(t == 96 and B == 205 and C % 16 == 0, 'literal target counts')
    C //= 16
    require(C == fixture['C'], 'terminal numerator recurrence')
    J, L = fixture['J0'], fixture['period']
    m = 13 * 3 ** (t + 7)
    r = next(10 + 13 * k for k in range(2187) if (2048 * (10 + 13 * k) - 1) % 2187 == 0)
    require(J >= 1000 and pow(2, L, m) == 1, 'exponent progression')
    require(
        (pow(2, J, m) - C - 3**t * r) % m == 0, 'ordinary source residue and incoming Q'
    )
    z = (F(1, 3**t), -F(C, 3**t))
    x = scale(z, F(93312, 13), F(319, 13))
    prev = scale(x, F(2048, 2187), -F(3767, 2187))
    pos(z)
    pos(x)
    pos(prev)
    for p in (z, x, prev, scale(z, 16, 27)):
        den = lcm(p[0].denominator, p[1].denominator)
        aa = int(den * p[0])
        bb = int(den * p[1])
        require((aa * pow(2, J, den) + bb) % den == 0, 'initial ordinary integrality')
        odd = den // 2 ** v2(den)
        require(pow(2, L, odd) == 1 % odd, 'initial integrality throughout ray')
    # Odd integrality at these starts follows from the congruence above
    # and the exact two-adic valuations. Each native row then preserves it.
    native(x, 0)
    native(prev, 0)
    cur = prev
    incoming_prods = []
    for e in (1, 2, 1, 2, 1, 2, 2):
        p = scale(cur, 3, 1)
        native(p, e)
        pos(p)
        incoming_prods.append(p)
        cur = scale(p, F(1, 2**e))
    require(cur == x, 'actual incoming Q')
    source_word = tuple(fixture['source_prefix'])
    cur = x
    source_prods = []
    for e in source_word:
        p = scale(cur, 3, 1)
        native(p, e)
        pos(p)
        source_prods.append(p)
        cur = scale(p, F(1, 2**e))
        pos(cur)
    require(len(source_word) == 134, 'source escape length')
    require(sum(source_word) == 211, 'source escape even count')
    P = (1, 2, 1, 2, 2)
    Q = (1, 2, 1, 2, 1, 2, 2)
    mac = {'A': P + P + Q, 'B': P + Q}
    accepted = tuple(a for name in 'BABABBABB' for a in mac[name])
    require(source_word[: len(accepted)] == accepted, 'complete source macro prefix')
    prefix = ()
    escape_at = None
    for i, a in enumerate(source_word, 1):
        prefix += (a,)
        if not any(q[: len(prefix)] == prefix for q in (P, Q)):
            escape_at = i
            break
        if prefix in (P, Q):
            prefix = ()
    require(escape_at == 134, 'first forbidden full P/Q exponent')
    cur = scale(z, 16, 27)
    target_prods = []
    pos((cur[0], cur[1] - 1))
    for e in w:
        p = scale(cur, 3, 1)
        native(p, e)
        pos(p)
        target_prods.append(p)
        cur = scale(p, F(1, 2**e))
        pos(cur)
        pos((cur[0], cur[1] - 1))
    p = scale(cur, 3, 1)
    target_prods.append(p)
    require(p == (F(1, 2**201), F(0)), 'last production is 2^(J-201)')
    # After the last native exponent J-201, the endpoint is one.
    require(J - 201 >= 1, 'positive last exponent')
    require(
        sum(source_word) - 7 - 201 == 3,
        'whole-source upper bound on the decisive exponent',
    )
    for e in (1, 2, 3):
        require(
            (2 ** (201 + e) - C) % 3**96 != 0,
            'no ordinary terminal point at the bounded exponent',
        )
    charge = scale(x, 3, 1)
    for p in target_prods:
        pos((charge[0] - p[0], charge[1] - p[1]))
    max_target = max(
        range(len(target_prods)), key=lambda i: (target_prods[i][0], target_prods[i][1])
    )
    peak = target_prods[max_target]
    require(
        peak == scale(z, F(2187, 8), 484),
        'complete target maximum in the source coordinate',
    )
    for p in target_prods:
        require(
            peak[0] >= p[0] and value((peak[0] - p[0], peak[1] - p[1]), 2**1000) >= 0,
            'one complete target maximum',
        )
    source_even = sum(source_word[:96])
    out = dict(
        J0=J,
        period=L,
        C=C,
        t=96,
        prefix_even=205,
        last_exponent='J-201',
        target_even='J+4',
        source_even_to_target_terminal=source_even,
        source_escape=134,
        source_complete_macros='BABABBABB',
        target_complete_max_step=max_target + 1,
        target_complete_max=[str(a) for a in peak],
        source_charge=[str(a) for a in charge],
        source_prefix=source_word,
        target_prefix=w,
        checks='passed at every parameter J=J0+period*k, k>=0',
    )
    print({k: v for k, v in out.items() if 'prefix' not in k}, flush=True)

    require(
        source_even == 152 and max_target == 6, 'source count and complete peak index'
    )
    return out
