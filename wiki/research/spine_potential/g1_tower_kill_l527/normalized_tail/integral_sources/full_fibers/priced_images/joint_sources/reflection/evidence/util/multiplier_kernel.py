"""Smaller multiplier-only kernel, with every numerator denominator paid."""

from .checks import ck
import json
from fractions import Fraction as F
from math import gcd, lcm, log2
from flint import fmpz_mat
from .endpoints import exponent, evaluate, val
from .images import source_bank


def run(h, extra):
    anchor = 64
    degree = h + extra
    q = F(2, 3)
    moment = [q ** exponent(k) for k in range(degree + 1)]
    rows = []
    for n in range(extra + 1, h):
        row = [moment[abs(j - n)] for j in range(degree + 1)]
        den = lcm(*(x.denominator for x in row))
        values = [int(x * den) for x in row]
        content = gcd(*values)
        rows.append([x // content for x in values])
    matrix = fmpz_mat(rows)
    hn, transform = matrix.transpose().hnf(transform=True)
    ck(transform * matrix.transpose() == hn, 'transform * matrix.transpose() == hn')
    kernel = [
        [int(transform[i, j]) for j in range(degree + 1)]
        for i in range(degree + 1)
        if not any((hn[i, j] for j in range(len(rows))))
    ]
    ck(len(kernel) == 2 * extra + 2, 'len(kernel) == 2 * extra + 2')
    red = fmpz_mat(kernel).lll()
    ck(not any(red * matrix.transpose()), 'not any(red * matrix.transpose())')
    cap = (anchor + 8) ** 2 // 2 + (anchor + 7) * degree + 1024
    rho, (S, T, E, d) = source_bank(cap, anchor)
    z = 3 * q**d
    results = []
    for i in range(red.nrows()):
        base = [int(red[i, j]) for j in range(degree + 1)]
        for sign in (-1, 1):
            a = [x - sign * y for x, y in zip(base, base[::-1])]
            gg = gcd(*a)
            if not gg:
                continue
            a = [x // gg for x in a]
            b = [F(0)] * (degree + 1)
            for n in range(1, h):
                b[n] = sum((a[j] * moment[n - j] / 2 for j in range(n)))
            for n in range(h, degree + 1):
                b[n] = -sum((a[j] * moment[j - n] / 2 for j in range(n, degree + 1)))
            ck(
                all(
                    (
                        b[n]
                        + sum((a[j] * moment[j - n] / 2 for j in range(n, degree + 1)))
                        == 0
                        for n in range(extra + 1, degree + 1)
                    )
                ),
                'all((b[n] + sum((a[j] * moment[j - n] / 2 for j in range(n, degree + 1))) == 0 for n in range(extra + 1, degree + 1)))',
            )
            ck(a[::-1] == [-sign * x for x in a], 'a[::-1] == [-sign * x for x in a]')
            ck(
                [F(a[degree - j], 2) + b[degree - j] for j in range(degree + 1)]
                == [sign * x for x in b],
                '[F(a[degree - j], 2) + b[degree - j] for j in range(degree + 1)] == [sign * x for x in b]',
            )
            av, bv = (evaluate(a, z), evaluate(b, z))
            U, V = (3**S * av, E * av + (1 << T - d) * bv)
            den = lcm(U.denominator, V.denominator)
            u, v = (int(U * den), int(V * den))
            content = gcd(u, v)
            ck(content, 'content')
            u, v = (u // content, v // content)
            if u < 0:
                u, v = (-u, -v)
            W = val((u * rho + v) % (1 << cap))
            ck(W is not None and W < cap, 'W is not None and W < cap')
            ck(
                abs(u) + abs(v) > (1 << W),
                'each returned multiplier-only row remains unpaid',
            )
            cden = lcm(*(x.denominator for x in b))
            coeff = [x * cden for x in a] + [int(x * cden) for x in b]
            ccontent = gcd(*coeff)
            results.append(
                dict(
                    row=i,
                    character=sign,
                    W=W,
                    price_bits=(abs(u) + abs(v)).bit_length(),
                    margin=W - log2(abs(u) + abs(v)),
                    positive=u > 0 and v >= 0,
                    cleared_coefficient_bits=max(
                        (abs(x // ccontent) for x in coeff)
                    ).bit_length(),
                    denominator_v2=val(cden),
                )
            )
    positives = [x for x in results if x['positive']]
    print(
        json.dumps(
            dict(
                h=h,
                extra=extra,
                dimension=len(kernel),
                best=max(results, key=lambda x: x['margin']),
                best_positive=max(positives, key=lambda x: x['margin'])
                if positives
                else None,
            )
        ),
        flush=True,
    )


def replay():
    for args in ((32, 4),):
        run(*args)
