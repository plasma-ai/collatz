"""Free coefficients in the two-contact kernel; exact finite supplier test."""

from .checks import ck
import json
from fractions import Fraction as F
from math import gcd, lcm, log2
from flint import fmpz_mat
from .endpoints import exponent, evaluate, val
from .images import source_bank


def run(anchor, h, extra):
    degree = h + extra
    q = F(2, 3)
    moments = [q ** exponent(k) / 2 for k in range(h)]
    eq = []
    for n in range(h):
        row = [F(0)] * (2 * degree + 2)
        row[degree + 1 + n] = 1
        for j in range(n):
            row[j] = -moments[n - j]
        eq.append(row)
    for n in range(degree - h + 1, degree + 1):
        row = [F(0)] * (2 * degree + 2)
        row[degree + 1 + n] = 1
        for j in range(n, degree + 1):
            row[j] = moments[j - n]
        eq.append(row)
    rows = []
    for row in eq:
        den = lcm(*(x.denominator for x in row))
        ints = [int(x * den) for x in row]
        content = gcd(*ints)
        rows.append([x // content for x in ints])
    matrix = fmpz_mat(rows)
    hn, transform = matrix.transpose().hnf(transform=True)
    ck(transform * matrix.transpose() == hn, 'transform * matrix.transpose() == hn')
    kernel = [
        [int(transform[i, j]) for j in range(2 * degree + 2)]
        for i in range(2 * degree + 2)
        if not any((hn[i, j] for j in range(2 * h)))
    ]
    ck(len(kernel) == 2 * extra + 2, 'len(kernel) == 2 * extra + 2')
    red = fmpz_mat(kernel).lll()
    ck(not any(red * matrix.transpose()), 'not any(red * matrix.transpose())')
    cap = (anchor + 8) * (anchor + 8) // 2 + (anchor + 7) * degree + 1024
    rho, (S, T, E, d) = source_bank(cap, anchor)
    ck(
        d == anchor + 7
        and anchor & anchor - 1 == 0
        and ((anchor.bit_length() - 1) % 2 == 0),
        'd == anchor + 7 and anchor & anchor - 1 == 0 and ((anchor.bit_length() - 1) % 2 == 0)',
    )
    z = 3 * q**d
    results = []
    for i in range(red.nrows()):
        aa = [int(red[i, j]) for j in range(degree + 1)]
        bb = [int(red[i, degree + 1 + j]) for j in range(degree + 1)]
        for sign in (-1, 1):
            a = [2 * x - sign * 2 * y for x, y in zip(aa, aa[::-1])]
            b = [2 * x + sign * (y + 2 * v) for x, y, v in zip(bb, aa[::-1], bb[::-1])]
            content = gcd(*a + b)
            if not content:
                continue
            a, b = ([x // content for x in a], [x // content for x in b])
            vec = a + b
            ck(
                all((sum((x * y for x, y in zip(row, vec))) == 0 for row in rows)),
                'all((sum((x * y for x, y in zip(row, vec))) == 0 for row in rows))',
            )
            av, bv = (evaluate(a, z), evaluate(b, z))
            U, V = (3**S * av, E * av + (1 << T - d) * bv)
            den = lcm(U.denominator, V.denominator)
            u, v = (int(U * den), int(V * den))
            gg = gcd(u, v)
            if not gg:
                continue
            u, v = (u // gg, v // gg)
            if u < 0:
                u, v = (-u, -v)
            W = val((u * rho + v) % (1 << cap))
            ck(W is not None and W < cap, 'W is not None and W < cap')
            ck(abs(u) + abs(v) > (1 << W), 'each returned primitive row remains unpaid')
            results.append(
                dict(
                    row=i,
                    character=sign,
                    W=W,
                    price_bits=(abs(u) + abs(v)).bit_length(),
                    margin=W - log2(abs(u) + abs(v)),
                    positive=u > 0 and v >= 0,
                    coefficient_bits=max((abs(x) for x in a + b)).bit_length(),
                )
            )
    positives = [r for r in results if r['positive']]
    print(
        json.dumps(
            dict(
                anchor=anchor,
                h=h,
                extra=extra,
                degree=degree,
                kernel_dimension=len(kernel),
                tested_characters=len(results),
                best=max(results, key=lambda x: x['margin']),
                best_positive=max(positives, key=lambda x: x['margin'])
                if positives
                else None,
            )
        ),
        flush=True,
    )


def replay():
    for args in (
        (16, 8, 1),
        (16, 8, 2),
        (16, 16, 2),
        (16, 16, 4),
        (64, 16, 2),
        (64, 16, 4),
        (64, 32, 4),
        (64, 32, 8),
        (64, 32, 12),
        (64, 48, 6),
    ):
        run(*args)
