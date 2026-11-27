"""Exact size-window identities and scoped counterexamples.

No universal estimate is inferred from these finite checks. Analytic arguments on the linked claim pages carry the universal consumers.
"""

from collections import Counter
from fractions import Fraction
import json


def need(test, detail):
    if not test:
        raise RuntimeError(detail)


def step(x, sign=1):
    return (3 * x + sign) // 2 if x % 2 else x // 2


def window(x):
    ell = max(1, x.bit_length() - 1)
    z, o = x, 0
    for _ in range(ell):
        o += z % 2
        z = step(z)
    return z, ell, o


def horizons():
    count = 0
    for m in range(1, 8192):
        x, o = m, 0
        for t in range(25):
            need(x // 3**o == m // 2**t, ('quotient', m, t, x, o))
            need((m < 2**t) == (x < 3**o), ('horizon', m, t, x, o))
            o += x % 2
            x = step(x)
            count += 1
    for K in range(1, 13):
        top = 2 * 3**K - 1
        H = top.bit_length() - 1
        arrivals = []
        for m in range(2**K, 2 ** (K + 1)):
            z, h, o = window(m)
            if z.bit_length() - 1 == H:
                arrivals.append((m, z))
        need(arrivals == [(2 ** (K + 1) - 1, top)], ('top-band singleton', K, arrivals))
    x = 118097
    y, h, o = window(x)
    need((y, h, o) == (319234, 16, 11), ('signed witness', y, h, o))
    need(3**o > 2**h, 'signed ratio must expand')
    print(
        json.dumps(
            dict(
                check='exact_quotients',
                pairs=count,
                top_singleton_bands=list(range(1, 13)),
                next_signed_expansion=dict(
                    source=2047,
                    birth=x,
                    endpoint=y,
                    lambda_fourth_root_power=str(Fraction(3**o, 2**h)),
                ),
            )
        )
    )


def boundaries():
    sources = list(range(1, 257)) + [63728127, 2**22 - 1, 2**55 - 1]
    cuts = [0, 1, 2, 4, 8, 16, 32, 64, 128, 256]
    inventories = 0
    for m in sources:
        for L in cuts:
            x, t, o = m, 0, 0
            difference = Counter()
            windows = []
            while t <= L:
                start = (x, t, o)
                difference[(t, o)] += 1
                z, h, a = window(x)
                t += h
                o += a
                x = z
                difference[(t, o)] -= 1
                windows.append((start, (x, t, o)))
            # The endpoint after the ordinary-time cutoff is kept, not killed.
            expected = Counter({(0, 0): 1, (t, o): -1})
            need(
                {k: v for k, v in difference.items() if v} == dict(expected),
                ('flux inventory', m, L, difference, expected),
            )
            z, ot, oo = m, 0, 0
            for start, end in windows:
                need(start == (z, ot, oo), ('start boundary', m, L, start, (z, ot, oo)))
                while ot < end[1]:
                    oo += z % 2
                    z = step(z)
                    ot += 1
                need(end == (z, ot, oo), ('end boundary', m, L, end, (z, ot, oo)))
                need(Fraction(3**oo, 2**ot) * m <= z, ('positive carry', m, L))
            inventories += 1
    print(
        json.dumps(
            dict(
                check='calendar_flux_inventory',
                inventories=inventories,
                sources=len(sources),
                cutoffs=cuts,
                controls=[13, 20, 27, 31, 63728127, 2**22 - 1, 2**55 - 1],
            )
        )
    )


def controls():
    for x in (1, 2):
        y = x
        o = 0
        for _ in range(2):
            o += y % 2
            y = step(y)
        rho = Fraction(3**o, 4)
        need(y == x and rho <= Fraction(3 * x, 3 * x + 1), ('cycle-bound', x, y, rho))
    y = 5
    o = 0
    for _ in range(3):
        o += y % 2
        y = step(y, -1)
    need(y == 5 and Fraction(3**o, 8) == Fraction(9, 8), 'minus cycle')
    # Native-five failure of the p=7/5 Holder window moment, exponent 7/8.
    need(2 * 5**7 > 3**8, 'five moment odd lower bound')
    need(Fraction(1, 2) ** 7 > Fraction(1, 2) ** 8, 'five moment even lower bound')
    need(Fraction(2, 7) < Fraction(59, 200), 'fractional norm vs transported moment')
    blocks = [
        (('1101110', '1110110'), 7, 5, Fraction(243, 128)),
        (('110', '101'), 3, 2, Fraction(9, 8)),
        (('11110111000', '11110110100'), 11, 7, Fraction(2187, 2048)),
    ]
    for pair, length, odds, factor in blocks:
        need(
            all(len(word) == length and word.count('1') == odds for word in pair),
            ('aligned block counts', pair),
        )
        need(
            Fraction(3**odds, 2**length) == factor and factor > 1,
            ('aligned block multiplier', pair, factor),
        )
    print(
        json.dumps(
            dict(
                check='native_controls',
                minus_cycle_multiplier='9/8',
                five_holder_moment='greater than one',
                finite_seed_norm_p='7/5',
                aligned_block_factors=[str(row[3]) for row in blocks],
            )
        )
    )


if __name__ == '__main__':
    horizons()
    boundaries()
    controls()
