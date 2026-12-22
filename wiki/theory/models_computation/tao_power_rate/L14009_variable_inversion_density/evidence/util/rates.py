"""Prove the support inequalities for the six unit classes."""

from __future__ import annotations

import subprocess
import sys
from fractions import Fraction as F
from math import ceil
from pathlib import Path

B = 10**12


def read(name, lm):
    """Check each flow and its swap in unit order 1, 4, 7, 2, 5, 8."""
    with open(name) as f:
        n, res, u = map(int, next(f).split())
        if not (0 < u and u**lm.denominator * 2**lm.numerator <= B**lm.denominator):
            raise ArithmeticError(
                '0 < u and u ** lm.denominator * 2 ** lm.numerator <= B ** lm.denominator'
            )
        c = [list(map(int, next(f).split())) for _ in range(n)]
        if not (n > 0 and all((len(v) == 6 and min(v) > 0 for v in c))):
            raise ArithmeticError(
                'n > 0 and all((len(v) == 6 and min(v) > 0 for v in c))'
            )
        pts = []
        for i in range(n):
            ps = []
            for j in range(res + 1):
                l = list(map(int, next(f).split()))
                if len(l) % 2:
                    raise ArithmeticError('expected index and weight pairs')
                v = [0] * (2 * n + 4)
                for k, y in zip(l[::2], l[1::2]):
                    if not (0 <= k < len(v) and y >= 0):
                        raise ArithmeticError('0 <= k < len(v) and y >= 0')
                    v[k] += y
                for r in [0, 1]:
                    out = [0] * 6
                    for k, m in enumerate(v[r * n : r * n + n]):
                        if m:
                            for t in range(6):
                                out[t] += m * c[k][t]
                    for t, z in enumerate([4, 3, 5, 0, 2, 1]):
                        sk = c[i][t] - 2 * v[2 * n + 2 * (1 - r) + t // 3]
                        m = v[2 * n + 2 * r + t - 1] if t in [1, 2] else 0
                        if not (sk >= 0 and 2 * out[z] <= B * sk + 6 * m * u):
                            raise ArithmeticError(
                                (i, j, r, t, sk, 2 * out[z] - B * sk - 6 * m * u)
                            )
                h, d = sum(v[:n]), sum(v[n : 2 * n])
                ps.extend([(h, d), (d, h)])
            pts.append(ps)
        if f.read().strip():
            raise ArithmeticError('extra moves after the vertex table')
    return c, pts


def knots(ps):
    """Yield endpoints of the upper envelope on the unit interval."""
    lines = []
    for l, h in sorted(set((l, h) for h, l in ps)):
        if lines and l == lines[-1][0]:
            lines.pop()
        while lines:
            q, p, w = lines[-1]
            t = F(p - h, l - q)
            if t > w:
                break
            lines.pop()
        lines.append((l, h, t if lines else F(0)))
    for l, h, t in lines:
        if t >= 1:
            break
        yield t, F(h + l * t, B)
    yield F(1), F(max(h + l for h, l in ps), B)


def exponential_bound(x, k):
    """Prove x**10**8 <= 2**k with an upper approximation of each power."""
    scale = 1 << 128
    if not (x > 0 and k >= 0):
        raise ArithmeticError('x > 0 and k >= 0')
    v, d = scale, 0
    for bit in bin(10**8)[2:]:
        v, d = (v * v + scale - 1) // scale, 2 * d
        if bit == '1':
            v = (v * x.numerator + x.denominator - 1) // x.denominator
        while v > 2 * scale:
            v, d = (v + 1) // 2, d + 1
    if not (d < k or (d == k and v <= scale)):
        raise ArithmeticError('d < k or (d == k and v <= scale)')


def measure(proposal, price, gain, expected):
    c, ps = read(proposal, F(price, 1000))
    # The coordinate bound for the three-trit comparison lifts each
    # of these six entries to three residues.
    if any(6 * max(v) > 3 * sum(v) for v in c):
        raise ArithmeticError('a lifted coordinate exceeds one sixth of the sum')
    b = F(100 - gain, 100)
    p, q = b.numerator, b.denominator
    if not (price > 0 and 0 < gain < 100):
        raise ArithmeticError('price > 0 and 0 < gain < 100')
    scale = F(6 * min(max(v) for v in c), min(sum(v) for v in c))
    nodes = [k for row in ps for k in knots(row)]
    a, d = expected
    exponential_bound(scale, d)
    C = ceil(B * 2.0 ** (-a / 10**8)) + 1
    exponential_bound(F(B, C), a)
    for x, y in nodes:
        X = ceil(B * float(x) ** (q / p)) + 1
        if not X**p * x.denominator**q >= B**p * x.numerator**q:
            raise ArithmeticError(
                'X ** p * x.denominator ** q >= B ** p * x.numerator ** q'
            )
        if not (y > 0 and (y * B / C) ** q >= F(B + X, 2 * B) ** p):
            raise ArithmeticError('y > 0 and (y * B / C) ** q >= F(B + X, 2 * B) ** p')
    return price, gain, a, d


def checked_rates(exe):
    table = Path(__file__).resolve().parents[1] / 'assets' / 'vertices.txt'
    vertices = Path('proposal.txt')
    moves = Path('moves.txt')
    count = 0
    lines = iter(table.read_text().splitlines())
    for line in lines:
        price, gain, charge, loss, num = map(int, line.split())
        if not (0 < price < 1000 and 0 < gain < 100 and (num > 0)):
            raise ArithmeticError('0 < price < 1000 and 0 < gain < 100 and (num > 0)')
        rows = [next(lines) for _ in range(num)]
        if not all(
            (len(row.split()) == 7 and min(map(F, row.split())) > 0 for row in rows)
        ):
            raise ArithmeticError(
                'all((len(row.split()) == 7 and min(map(F, row.split())) > 0 for row in rows))'
            )
        vertices.write_text('\n'.join(rows) + '\n')
        with moves.open('wb') as out:
            subprocess.run(
                [exe, str(price / 1000), str(gain / 100), vertices],
                stdout=out,
                check=True,
            )
        count += 1
        yield measure(moves, price, gain, (charge, loss))
    if not count == 24:
        raise ArithmeticError('count == 24')


sizes = (24, 33, 39, 51, 15)
U = 65536
Q = 1 << 30
RATE = 10**8


def loss_up(ratio):
    # Binary log by repeated squaring with upper rounding.
    if not 1 <= ratio < 1024:
        raise ArithmeticError('1 <= ratio < 1024')
    whole = 0
    while ratio >= 2:
        ratio /= 2
        whole += 1
    P = 1 << 96
    x = ceil(ratio * P)
    for _ in range(16):
        whole *= 2
        x = (x * x + P - 1) // P
        if x >= 2 * P:
            whole += 1
            x = (x + 1) // 2
    if not x <= 2 * P:
        raise ArithmeticError('x <= 2 * P')
    return whole + 1


if __name__ == '__main__':
    for p, g, a, scale in checked_rates(sys.argv[1]):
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
            extra = F(15, 100) if size == 15 else F(2, 1000)
            losses.append(
                loss_up(1 / (1 - F(t, Q) ** size)) + ceil(U * (F(scale, RATE) + extra))
            )
        print(p, g, a, Q + 1 - t, t, *losses)
