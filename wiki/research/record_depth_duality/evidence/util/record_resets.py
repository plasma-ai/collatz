"""Exact first-record resets of any finite rational-pole credit."""
from __future__ import annotations

from fractions import Fraction as F

from .native import require


def valuation2(x):
    x = F(x)
    require(x, 'x')

    def v(n):
        n = abs(n)
        return (n & -n).bit_length() - 1

    return v(x.numerator) - v(x.denominator)


def step(x, a, c):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def reset(a, c, k, b):
    require((2**b - c) % (a - 2) == 0, '(2 ** b - c) % (a - 2) == 0')
    z = (2**b - c) // (a - 2)
    r = 2**k * z
    ell = 0
    while a**ell <= 2 ** (k + ell):
        ell += 1
    require(b > ell, 'b > ell')
    states = [r]
    for _ in range(k + ell):
        states.append(step(states[-1], a, c))
    require(
        all((0 < x < r for x in states[1:-1])), 'all((0 < x < r for x in states[1:-1]))'
    )
    require(states[-1] > r, 'states[-1] > r')
    require(states[k] == z, 'states[k] == z')
    y = (a**ell * 2 ** (b - ell) - c) // (a - 2)
    require(states[-1] == y, 'states[-1] == y')
    pole = F(-c, a - 2)
    require(valuation2(y - pole) == b - ell, 'valuation2(y - pole) == b - ell')
    require(
        valuation2(r - 2**k * pole) == b + k, 'valuation2(r - 2 ** k * pole) == b + k'
    )
    return {
        'a': a,
        'c': c,
        'k': k,
        'B': b,
        'odd_steps': ell,
        'first_new_record_time': k + ell,
        'start': r,
        'end': y,
        'states': states,
        'terminal_pole': str(pole),
        'starting_pole': str(2**k * pole),
    }


def run():
    cases = []
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for k in range(1, 6):
            for b in (20, 40, 80):
                cases.append(reset(a, c, k, b))
    poles = [F(-1), F(-2), F(-4), F(-8), F(-16), F(-5, 3), F(-10)]
    k = next((k for k in range(1, 10) if F(-(2**k)) not in poles))
    records = []
    for b in (20, 40, 80, 120):
        row = reset(3, 1, k, b)
        r, y = (row['start'], row['end'])
        hv0 = max((valuation2(r - p) for p in poles))
        hv1 = max((valuation2(y - p) for p in poles))
        initial = [valuation2(r - p) for p in poles]
        stabilized = [valuation2(F(-(2**k)) - p) for p in poles]
        require(initial == stabilized, 'initial == stabilized')
        require(hv1 >= b - row['odd_steps'], "hv1 >= b - row['odd_steps']")
        records.append(
            {
                **row,
                'initial_height': hv0,
                'final_height': hv1,
                'initial_individual_valuations': initial,
            }
        )
    require(
        len({row['initial_height'] for row in records}) == 1,
        "len({row['initial_height'] for row in records}) == 1",
    )
    out = {
        'control_paths_checked': len(cases),
        'simple_three_step_reset': reset(3, 1, 1, 6),
        'finite_poles': [str(p) for p in poles],
        'missing_starting_pole': str(F(-(2**k))),
        'finite_pole_record_resets': records,
    }
    require(
        out['simple_three_step_reset']['states'] == [126, 63, 95, 143],
        'literal three-step record reset',
    )
    require(
        [r['final_height'] for r in records] == [11, 31, 71, 111],
        'finite-pole record reset heights',
    )
    return out
