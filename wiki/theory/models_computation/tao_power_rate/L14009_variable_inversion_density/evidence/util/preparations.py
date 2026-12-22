"""Bound two prepared masses and the additional spectral norm."""

from __future__ import annotations

import json
import sys
from bisect import bisect_right
from fractions import Fraction as F
from functools import cache
from math import ceil, comb, isqrt
from pathlib import Path

import receivers as seedq

assets = Path(__file__).resolve().parents[1] / 'assets'
M = 3**41
ADDRESS = 23967703934892055739
UNIT = M << 74
POWERS = [3**j for j in range(40, -1, -1)]
SCALE = 10**12


def read_tape():
    data = (assets / 'native.bin').read_bytes()
    if not len(data) == 194561 * 44:
        raise ArithmeticError('len(data) == 194561 * 44')
    tape = [int.from_bytes(data[i : i + 44], 'little') for i in range(0, len(data), 44)]
    x = [w % 2**32 for w in tape]
    if not (x[0] == 0 and x[-1] == 2**28 and all((a < b for a, b in zip(x, x[1:])))):
        raise ArithmeticError(
            'x[0] == 0 and x[-1] == 2 ** 28 and all((a < b for a, b in zip(x, x[1:])))'
        )
    return tape, x


def accepts(c):
    """The 41 distinct powers of two decode from low to high."""
    for power in POWERS:
        c -= power * (c & -c)
        if c <= 0:
            return c == 0 and power == 1
    return False


def tally(tape, x, rates):
    plus, minus, unit = rates

    def primitives(a):
        a = max(0, min(a, UNIT * x[-1]))
        i = bisect_right(x, a // UNIT) - 1
        r = tape[i]
        u = (r >> 192) % (1 << 80)
        v = (r >> 272) % (1 << 80)
        f = (r >> 32) % (1 << 60)
        h = (r >> 92) % (1 << 60)
        return u * UNIT + (a - UNIT * x[i]) * f, v * UNIT + (a - UNIT * x[i]) * h

    num = total = 0
    for t in range(67, 144):
        a = 59 << (t - 6)
        b = a + (1 << (t - 67))
        c = b - (b - (ADDRESS << t)) % M
        if c % 2 == 0:
            c -= M
        pos = plus * 497**41 * (10**7 * 10451048) ** t
        neg = minus * 545**41 * (10**7 * 9966654) ** t
        den = unit * 500**41 * (9966654 * 10451048) ** t
        while c > max(0, a - 8192 * M):
            if accepts(c):
                if not (
                    0 < c < 1 << t and c % 2 == 1 and ((c - (ADDRESS << t)) % M == 0)
                ):
                    raise ArithmeticError(
                        '0 < c < 1 << t and c % 2 == 1 and ((c - (ADDRESS << t)) % M == 0)'
                    )
                left = (((59 << 68) + 1) << t) - (c << 74)
                right = left + (126 << t)
                u, v = primitives(left << 15)
                U, V = primitives(right << 15)
                credit = (
                    3 * SCALE * ((U - u) * pos - (V - v) * neg) // (den << (84 + t))
                )
                if credit > 0:
                    num += 1
                    total += credit
            c -= 2 * M
    return num, total


RATES = (55480, 40445, 100000)
MASS = F('8.475')


def prices600():
    plus, minus, unit = RATES
    p = [seedq.clock(1028, i) for i in range(450, 520)]
    scale = 1 << 3195
    counts = [int(v * scale) for v in p]
    if not all((v * scale == u for v, u in zip(p, counts))):
        raise ArithmeticError('all((v * scale == u for v, u in zip(p, counts)))')
    for j in range(41, 401):
        t = 87 + (3**j).bit_length()
        n = 1028 - t
        pos = plus * 497**j * (10**7 * 10451048) ** t
        neg = minus * 545**j * (10**7 * 9966654) ** t
        den = unit * 500**j * (9966654 * 10451048) ** t
        if j == 400:
            if not 2 * pos <= neg:
                raise ArithmeticError('2 * pos <= neg')
        bill = 512 * max(0, 2 * pos - neg) + 489 * max(0, 2 * pos - 3 * neg)
        if bill == 0:
            continue
        joint = sum(c * comb(n, i - j) for i, c in enumerate(counts, 450))
        if not (bill + den) * (scale << n) <= 2000 * den * joint:
            raise ArithmeticError(j)


H, L, R, m = 800, 335, 405, 456
rates = (5638, 5034, 10000)
MASS = F('8.077')
D = 1 << 96


def prices():
    plus, minus, unit = rates
    scale = 1 << (4223 - H)
    counts = [seedq.clock(H, i) * scale for i in range(L, R + 1)]
    if not all((v.denominator == 1 for v in counts)):
        raise ArithmeticError('all((v.denominator == 1 for v in counts))')
    for j in range(41, L):
        t = 87 + (3**j).bit_length()
        n = H - t
        if not n > 0:
            raise ArithmeticError('n > 0')
        pos = plus * 497**j * (10**7 * 10451048) ** t
        neg = minus * 545**j * (10**7 * 9966654) ** t
        den = unit * 500**j * (9966654 * 10451048) ** t
        if neg >= 2 * pos:
            break
        bill = 512 * max(0, 2 * pos - neg) + 489 * max(0, 2 * pos - 3 * neg)
        joint = sum(int(v) * comb(n, i - j) for i, v in enumerate(counts, L))
        if not (bill + den) * (scale << n) <= 2000 * den * joint:
            raise ArithmeticError(j)
    if not neg >= 2 * pos:
        raise ArithmeticError('neg >= 2 * pos')
    if not 3**m * 2**77 <= 2**H:
        raise ArithmeticError('3 ** m * 2 ** 77 <= 2 ** H')
    if not seedq.K * (F(1, 2**67) + F(1, 2**79) + F(1, 2**77)) <= F('.751'):
        raise ArithmeticError(
            "seedq.K * (F(1, 2 ** 67) + F(1, 2 ** 79) + F(1, 2 ** 77)) <= F('.751')"
        )
    if not F('.751') * (R - L + 1) * 2**80 * F(3**R, 2**H) * 4224 * 4223 / 4 < F(
        '1e-12'
    ):
        raise ArithmeticError(
            "F('.751') * (R - L + 1) * 2 ** 80 * F(3 ** R, 2 ** H) * 4224 * 4223 / 4 < F('1e-12')"
        )
    print('cut', j, 'mass', float(MASS), 'cap', float(cap()), file=sys.stderr)


def cap():
    return F('.751') * seedq.rho * sum(seedq.clock(H, i) for i in range(L, R + 1))


def spectral():
    data = json.loads((assets / 'spectral.json').read_text())
    cuts, arcRoot, arcLate = (data[k] for k in ('cuts', 'arcRoot', 'arcLate'))
    rows = [(a, b, int(v, 16)) for a, b, v in data['rows']]
    if not (
        len(rows) == 45 and len(cuts) == 46 and (len(arcRoot) == len(arcLate) == 40)
    ):
        raise ArithmeticError(
            'len(rows) == 45 and len(cuts) == 46 and (len(arcRoot) == len(arcLate) == 40)'
        )
    if not (cuts[0] == 600 and cuts[-1] == 2400):
        raise ArithmeticError('cuts[0] == 600 and cuts[-1] == 2400')

    @cache
    def unmarked(s):
        low = data['low'][s]
        return (D * D + low - 1) // low

    @cache
    def arc(s):
        if not 20 <= s <= 800:
            raise ArithmeticError('20 <= s <= 800')
        return data['steep'][min(176, s)]

    @cache
    def marked(s):
        if not 20 <= s <= 800:
            raise ArithmeticError('20 <= s <= 800')
        w = min(s, 205) - 4
        return ceil(
            F(
                5 * D * 40**w * 157 ** max(0, s - 205),
                13 * 41**w * 158 ** max(0, s - 205),
            )
        )

    def amp(l, u, j, i):
        if j >= 0:
            x, y, v = rows[j]
            if x <= i <= y:
                if not (l >= i and u - i <= 800):
                    raise ArithmeticError('l >= i and u - i <= 800')
                return ((v >> (20 * (i - x))) % (1 << 20)) << 68
        r = min(800, l + 1 - i)
        if r < 20:
            return D
        if u <= 2044:
            val = (marked(r) + unmarked(r) + 1) // 2
            if j < 40:
                j = max(j, 0)
                if not u <= cuts[j + 1]:
                    raise ArithmeticError('u <= cuts[j + 1]')
                val = min(
                    val, (arcRoot[j] * arc(r) + arcLate[j] * marked(r) + D - 1) // D
                )
            return val
        if not l >= 2044:
            raise ArithmeticError('l >= 2044')
        return (unmarked(r) + unmarked(l + 1 - 2044) + 1) // 2

    levels = list(range(m, 600, 11)) + cuts
    total = 0
    for l, u in zip(levels, levels[1:]):
        j = cuts.index(l) if l >= 600 else -1
        h = max(H, (317 * u + 199) // 200 + 77)
        if not (3**u <= 1 << h - 77 and h < 4088):
            raise ArithmeticError('3 ** u <= 1 << h - 77 and h < 4088')
        n = h - H
        tails = seedq.tails(n)

        def tail(k):
            return tails[max(0, min(n + 1, k))]

        charge = 0
        for i in range(L, min(2043, R + n) + 1):
            z = tail(i - R) - tail(i - L + 1)
            if not 0 <= z <= 1 << n:
                raise ArithmeticError('0 <= z <= 1 << n')
            if not z:
                continue
            if i < 2044 - (4223 - h):
                continue
            p = seedq.clock(h, i)
            w = min(amp(l, u, j, i), ceil(D * p))
            charge += w * (isqrt(z * D * D >> n) + 1)
        cost = F(751 * charge, 1000 * D * D)
        if u <= 2044:
            cost *= seedq.rho
        total += cost**2
    sigma = F(isqrt(total.numerator * 10**12 // total.denominator) + 1, 10**6)
    print('sigma', float(sigma), file=sys.stderr)
    return sigma


if __name__ == '__main__':
    prices600()
    prices()
    grid = read_tape()
    for multipliers, lower in [(RATES, F('8.475')), (rates, F('8.077'))]:
        count, total = tally(*grid, multipliers)
        print('prefixes', count, 'mass units', total)
        if not total >= lower * SCALE:
            raise ArithmeticError('total >= lower * SCALE')
    if not spectral() <= F('.143852'):
        raise ArithmeticError("spectral() <= F('.143852')")
