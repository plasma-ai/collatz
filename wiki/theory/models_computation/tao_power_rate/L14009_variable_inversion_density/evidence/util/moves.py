"""Verify the ternary transfer certificates and print integer table rows."""

from __future__ import annotations

import subprocess
import sys
from fractions import Fraction as F
from math import ceil
from pathlib import Path

from rates import checked_rates, knots, loss_up

B = 10**12
RATE = 10**8
UNITS = [a + 3 * b + 9 * c for a in (1, 2) for b in range(3) for c in range(3)]
assets = Path(__file__).resolve().parents[1] / 'assets'


def checked_points(stream, lam):
    n, u = map(int, next(stream).split())
    if not (0 < u and u**lam.denominator * 2**lam.numerator <= B**lam.denominator):
        raise ArithmeticError(
            '0 < u and u ** lam.denominator * 2 ** lam.numerator <= B ** lam.denominator'
        )
    c = [list(map(int, next(stream).split())) for _ in range(n)]
    if not (n > 0 and all((len(v) == 18 and min(v) > 0 for v in c))):
        raise ArithmeticError('n > 0 and all((len(v) == 18 and min(v) > 0 for v in c))')
    if not all((6 * max(v) <= sum(v) for v in c)):
        raise ArithmeticError('all((6 * max(v) <= sum(v) for v in c))')
    polygons = []
    for i in range(n):
        points = set()
        for _ in range(int(next(stream))):
            entries = list(map(int, next(stream).split()))
            if not len(entries) % 2 == 0:
                raise ArithmeticError('len(entries) % 2 == 0')
            v = [0] * (2 * n + 12)
            for k, y in zip(entries[::2], entries[1::2]):
                if not (0 <= k < len(v) and y >= 0):
                    raise ArithmeticError('0 <= k < len(v) and y >= 0')
                v[k] += y
            for r in (0, 1):
                out = [0] * 18
                for k, m in enumerate(v[r * n : (r + 1) * n]):
                    if m:
                        for t in range(18):
                            out[t] += m * c[k][t]
                for t, x in enumerate(UNITS):
                    z = UNITS.index(14 * x % 27)
                    sk = c[i][t] - 2 * v[2 * n + 6 * (1 - r) + t // 3]
                    m = 0
                    if x % 9 in (4, 7):
                        m = v[2 * n + 6 * r + UNITS.index((x - 1) // 3) // 3]
                    if not (sk >= 0 and 2 * out[z] <= B * sk + 6 * m * u):
                        raise ArithmeticError(
                            'sk >= 0 and 2 * out[z] <= B * sk + 6 * m * u'
                        )
            h, l = sum(v[:n]), sum(v[n : 2 * n])
            points.update([(h, l), (l, h)])
        if not points:
            raise ArithmeticError('points')
        polygons.append(points)
    if not stream.read().strip() == '':
        raise ArithmeticError("stream.read().strip() == ''")
    return c, polygons


def log_up(ratio, divisor=1):
    # Upper binary logarithm by upward-rounded repeated squaring.
    if not (ratio > 0 and divisor > 0):
        raise ArithmeticError('ratio > 0 and divisor > 0')
    if ratio <= 1:
        return 0
    ratio = max(F(1), ratio)
    k = ratio.numerator.bit_length() - ratio.denominator.bit_length()
    if 2**k > ratio:
        k -= 1
    precision = 2**128
    x = ceil(precision * ratio / (2**k))
    for _ in range(48):
        k *= 2
        x = (x * x + precision - 1) // precision
        if x >= 2 * precision:
            k += 1
            x = (x + 1) // 2
    return ceil(F((k + 1) * RATE, 2**48 * divisor))


def verify(path):
    l, g = map(int, path.stem.split('-'))
    if not (0 < g < 100 and l >= 0):
        raise ArithmeticError('0 < g < 100 and l >= 0')
    with path.open() as f:
        c, polygons = checked_points(f, F(l, 1000))
    b = 1 - F(g, 100)
    p, q = b.numerator, b.denominator
    worst = F(0)
    for points in polygons:
        for t, y in knots(points):
            # The float only proposes an upper bound for t^(q/p).
            X = ceil(B * float(t) ** (q / p)) + 1
            if not (X**p * t.denominator**q >= B**p * t.numerator**q and y > 0):
                raise ArithmeticError(
                    'X ** p * t.denominator ** q >= B ** p * t.numerator ** q and y > 0'
                )
            worst = max(worst, F(B + X, 2 * B) ** p / y**q)
    scale = F(18 * min(max(v) for v in c), min(sum(v) for v in c))
    return l, g, log_up(worst, q), log_up(scale)


def expand(line):
    values = []
    for field in line.split():
        count, _, value = field.rpartition('*')
        n = int(count or '1')
        x = int(value)
        if not (0 < n <= 19 and x > 0):
            raise ArithmeticError('0 < n <= 19 and x > 0')
        values.extend([f'{x // B}.{x % B:012d}'] * n)
    if not len(values) == 19:
        raise ArithmeticError('len(values) == 19')
    return ' '.join(values)


def family(name, exe):
    lines = iter((assets / (name + '.txt')).read_text().splitlines())
    data = Path('proposal.txt')
    for line in lines:
        p, g, a, d, quota, num = map(int, line.split())
        if not num > 0:
            raise ArithmeticError('num > 0')
        data.write_text('\n'.join(expand(next(lines)) for _ in range(num)) + '\n')
        moves = Path(f'{p}-{g}.txt')
        with moves.open('wb') as out:
            subprocess.run(
                [exe, str(p / 1000), str(g / 100), data, str(quota / 10**8)],
                check=True,
                stdout=out,
            )
        l, h, c, s = verify(moves)
        if not ((l, h) == (p, g) and c <= a and (s <= d)):
            raise ArithmeticError('(l, h) == (p, g) and c <= a and (s <= d)')
        yield p, g, a, d


def all_rates(six, full, reduced):
    yield from checked_rates(six)
    yield from family('high', full)
    yield from family('compact', reduced)
    yield from family('extra', full)


sizes = (24, 33, 39, 51)
U = 65536
Q = 1 << 30
RATE = 10**8

for p, g, a, scale in all_rates(*sys.argv[1:]):
    if not (0 < g < 100 and 0 < p < 1000 and (a >= 0) and (scale >= 0)):
        raise ArithmeticError(
            '0 < g < 100 and 0 < p < 1000 and (a >= 0) and (scale >= 0)'
        )
    t = ceil(Q * 2 ** (-p / 1000))
    if not (t - 1) ** 1000 * 2**p <= Q**1000 <= t**1000 * 2**p:
        raise ArithmeticError(
            '(t - 1) ** 1000 * 2 ** p <= Q ** 1000 <= t ** 1000 * 2 ** p'
        )
    losses = []
    for size in sizes:
        extra = F(5, 1000)
        losses.append(
            loss_up(1 / (1 - F(t, Q) ** size)) + ceil(U * (F(scale, RATE) + extra))
        )
    counts = (1668, 3605, 6477, 9793, 12690, 13975, 13223, 10489, 6772, 3570)
    # A single bound of 13009 exclusions over all counts and classes.
    for k in (6, 7, 8, 9):
        z = F(t - 1, Q)
        values = [z**i for i in range(16 - k)]
        costs = counts[k - 6 :]

        def gain(x):
            return sum(min(v, x * m) for v, m in zip(values, costs)) - F(13009, 6) * x

        cutoff = max(gain(v / m) for v, m in zip(values, costs))
        if not cutoff > 0:
            raise ArithmeticError('cutoff > 0')
        losses.append(
            loss_up((1 + F(1, 6) + F(1, 2**15)) / (1 - F(t, Q)) / cutoff)
            + ceil(U * F(scale, RATE))
        )
    print(p, g, a, Q + 1 - t, t, *losses)
