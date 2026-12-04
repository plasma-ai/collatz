"""Check the retained straight-line word by intervals and modular arithmetic."""

import json
from fractions import Fraction as F
from pathlib import Path

from .checks import require
from .core import affine, at


def run():
    data = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets/high_resonant.json').read_text()
    )
    slp = data['SLP']
    root = data['SLP_root']
    require(len(slp) == 56 and root == 55, '56-node straight-line source')
    P = (1, 2) * 7 + (1, 2, 3)
    Q = (1, 2) * 8 + (1, 2, 3)
    a, alpha = affine(P)
    b, beta = affine(Q)
    c = alpha / (1 - a)
    d = at((b, beta), c) - c
    d2 = (1 + b) * d
    prime = 2236003291
    modulus = prime**3
    scale = 1 << 256

    def rat(x):
        x = F(x)
        z = x.numerator * scale
        return z // x.denominator, -(-z // x.denominator)

    def add(x, y):
        return x[0] + y[0], x[1] + y[1]

    def mul(x, y):
        require(min(*x, *y) >= 0, 'nonnegative interval multiplication')
        return x[0] * y[0] // scale, -(-(x[1] * y[1]) // scale)

    def red(x):
        return x.numerator * pow(x.denominator, -1, modulus) % modulus

    def compose(x, y):
        return y[0] * x[0] % modulus, (y[0] * x[1] + y[1]) % modulus

    # Each record carries slope and translation intervals, a lower bound
    # for every prefix slope, modular affine maps, counts and run summaries.
    values = []
    for index, row in enumerate(slp):
        if row == ['P']:
            values.append(
                (
                    (rat(a), rat(0)),
                    rat(a),
                    (red(a), 0),
                    tuple(map(red, affine(P))),
                    1,
                    0,
                    (1, None, None, None, None),
                )
            )
        elif row == ['QQ']:
            values.append(
                (
                    (rat(b * b), rat(d2)),
                    rat(1),
                    (red(b * b), red(d2)),
                    tuple(map(red, affine(Q * 2))),
                    0,
                    1,
                    (1, 0, 0, None, None),
                )
            )
        else:
            require(
                row[0] == 'cat' and 0 <= row[1] < index and 0 <= row[2] < index,
                'acyclic concatenation indices',
            )
            x, y = values[row[1]], values[row[2]]
            aff = (mul(y[0][0], x[0][0]), add(mul(y[0][0], x[0][1]), y[0][1]))
            prod = mul(x[0][0], y[1])
            minpref = (min(x[1][0], prod[0]), min(x[1][1], prod[1]))
            rx, ry = x[6], y[6]
            gaps = [v for v in (rx[3], rx[4], ry[3], ry[4]) if v is not None]
            if rx[2] is not None and ry[1] is not None:
                gaps.append(rx[0] - 1 - rx[2] + ry[1])
            first = (
                rx[1]
                if rx[1] is not None
                else (rx[0] + ry[1] if ry[1] is not None else None)
            )
            last = rx[0] + ry[2] if ry[2] is not None else rx[2]
            runs = (
                rx[0] + ry[0],
                first,
                last,
                min(gaps) if gaps else None,
                max(gaps) if gaps else None,
            )
            values.append(
                (
                    aff,
                    minpref,
                    compose(x[2], y[2]),
                    compose(x[3], y[3]),
                    x[4] + y[4],
                    x[5] + y[5],
                    runs,
                )
            )
    aff, minpref, md, uncentered, pc, qqc, runs = values[root]
    require(
        (pc, qqc) == (data['P_count'], data['QQ_count']) == (12422240500, 3023699751),
        'exact macro counts',
    )
    require(
        (17 * pc + 38 * qqc, 27 * pc + 60 * qqc) == (326078679038, 516822478560),
        'exact type',
    )
    ai, bi = aff
    require(0 < ai[0] <= ai[1] < scale and bi[0] > 0, 'positive contracting closure')
    ulo, uhi = F(bi[0], scale - ai[0]), F(bi[1], scale - ai[1])
    lower = c + F(minpref[0], scale) * ulo
    require(lower > 926004444331, 'every macro cut exceeds native floors')
    require(
        1192155932623 < c + ulo <= c + uhi < 1192155932624,
        'strict noninteger initial cut',
    )
    den, num = (1 - md[0]) % modulus, md[1]
    require(den % prime == num % prime == 0, 'one resonant factor')
    require(
        den % (prime * prime) != 0 and num % (prime * prime) != 0,
        'exact resonant valuations one',
    )
    ur = (num // prime) * pow(den // prime, -1, prime) % prime
    require(
        ur == 1033595096 and (ur + red(c)) % prime == 671888678,
        'resonant ordinary-quotient test fails',
    )
    require(
        (uncentered[0], (uncentered[1] + (uncentered[0] - 1) * red(c)) % modulus) == md,
        'uncentered modular reconstruction',
    )
    lam = 1 + (1 - a) * F(2**30, prime) / a
    require(
        lam.denominator % prime == 0 and (lam.denominator // prime) % prime != 0,
        'target slope has valuation minus one',
    )
    require(lam.numerator % prime != 0 and red(c) % prime != 0, 'no pole cancellation')
    seam = runs[0] - 1 - runs[2] + runs[1]
    require(
        min(runs[3], seam) == 4 and max(runs[4], seam) == 5,
        'cyclic P runs four or five',
    )
    require(
        (red(b * b) - 1) % prime == red(d2) % prime == 0 and red(a) % prime != 0,
        'every valid recurring cut fails the same gate',
    )
    floors = []
    for word in (P, Q):
        n, e = len(word), sum(word)
        numerator = int(affine(word)[1] * 2**e)
        mod = 2 ** (e + 1)
        res = (2**e - numerator) * pow(3**n, -1, mod) % mod
        floors.append(next(res + j * mod for j in range(3) if (res + j * mod) % 3 == 2))
    require(floors == [570425339, 268435451], 'actual native input floors')
