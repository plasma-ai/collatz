"""Exact endpoint, Schur, and binary tests for finite reflection contacts."""

from .checks import ck
import json
from fractions import Fraction as F
from math import gcd, lcm, log2
from flint import fmpq, fmpq_mat


def frac(x):
    return F(int(x.numerator), int(x.denominator))


def val(x, p=2):
    x = F(x)
    if not x:
        return None
    a, b = (abs(x.numerator), x.denominator)
    result = 0
    while a % p == 0:
        a //= p
        result += 1
    while b % p == 0:
        b //= p
        result -= 1
    return result


def exponent(k):
    return k * (k + 1) // 2 - sum((j.bit_count() % 2 for j in range(k)))


def mat(rows):
    return fmpq_mat(
        [[fmpq(F(x).numerator, F(x).denominator) for x in row] for row in rows]
    )


def solve(rows, rhs):
    answer = mat(rows).solve(mat(rhs))
    return [
        [frac(answer[i, j]) for j in range(answer.ncols())]
        for i in range(answer.nrows())
    ]


def convolve(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def evaluate(a, z):
    v = F(0)
    for c in reversed(a):
        v = v * z + c
    return v


def endpoint(h, q=F(2, 3)):
    moments = [q ** exponent(k) for k in range(h + 1)]
    rows = [[moments[abs(i - j)] for j in range(1, h)] for i in range(1, h)]
    rhs = [[-moments[i], -moments[h - i]] for i in range(1, h)]
    sol = solve(rows, rhs) if h > 1 else []
    left = [F(1)] + [r[0] for r in sol] + [F(0)]
    right = [F(0)] + [r[1] for r in sol] + [F(1)]
    ck(right == left[::-1], 'right == left[::-1]')
    ck(
        all((val(x) is None or val(x) >= 1 for x in left[1:-1])),
        'all((val(x) is None or val(x) >= 1 for x in left[1:-1]))',
    )
    s = sum((moments[j] * left[j] for j in range(h + 1)))
    t = sum((moments[h - j] * left[j] for j in range(h + 1)))
    ck(val(s) == 0 and (not t or val(t) >= 1), 'val(s) == 0 and (not t or val(t) >= 1)')
    ck(F(8, 5265) <= s <= 5 and abs(t) < s, 'F(8, 5265) <= s <= 5 and abs(t) < s')
    pairs = []
    for ah in (-1, 1):
        a = [x + ah * y for x, y in zip(left, right)]
        b = (
            [F(0)]
            + [sum((a[j] * moments[n - j] / 2 for j in range(n))) for n in range(1, h)]
            + [F(-ah, 2)]
        )
        ck(a[::-1] == [ah * x for x in a], 'a[::-1] == [ah * x for x in a]')
        ck(
            all(
                (
                    b[n] + sum((a[j] * moments[j - n] / 2 for j in range(n, h + 1)))
                    == 0
                    for n in range(1, h)
                )
            ),
            'all((b[n] + sum((a[j] * moments[j - n] / 2 for j in range(n, h + 1))) == 0 for n in range(1, h)))',
        )
        ck(
            sum((a[j] * moments[h - j] / 2 for j in range(h))) - b[h]
            == (t + ah * s) / 2,
            'sum((a[j] * moments[h - j] / 2 for j in range(h))) - b[h] == (t + ah * s) / 2',
        )
        ck(val((t + ah * s) / 2) == -1, 'val((t + ah * s) / 2) == -1')
        pairs.append((a, b))
    cross0 = convolve(pairs[0][0], pairs[1][1])
    cross1 = convolve(pairs[1][0], pairs[0][1])
    cross = [x - y for x, y in zip(cross0, cross1)]
    ck(
        cross == [F(0)] * h + [-s] + [F(0)] * h,
        'cross == [F(0)] * h + [-s] + [F(0)] * h',
    )
    den = lcm(*(x.denominator for x in left))
    ck(den % 2, 'den % 2')
    height = max((abs(int(den * x)) for x in left))
    print(
        json.dumps(
            dict(
                test='endpoint',
                h=h,
                q=str(q),
                left_den_bits=den.bit_length(),
                left_height_bits=height.bit_length(),
                s_numerator_bits=s.numerator.bit_length(),
                s_denominator_bits=s.denominator.bit_length(),
                t_v2=val(t),
                real_left_l1=float(sum((abs(x) for x in left))),
                s=float(s),
                t=float(t),
            )
        ),
        flush=True,
    )
    return (left, right, pairs, s, t)


def binary_schur(h, q=F(2, 3)):
    ck(h % 2 == 0, 'h % 2 == 0')
    evens, odds = (list(range(0, h + 1, 2)), list(range(1, h, 2)))
    gauss = [
        [q ** (2 * (i - j) ** 2) for j in range(len(odds))] for i in range(len(odds))
    ]
    cross = [[q ** exponent(abs(i - j)) for j in odds] for i in evens]
    rhs = [[cross[j][i] for j in range(len(evens))] for i in range(len(odds))]
    sol = solve(gauss, rhs)
    schur = [
        [
            q ** (2 * (i - j) ** 2)
            - sum((cross[i][k] * sol[k][j] for k in range(len(odds))))
            for j in range(len(evens))
        ]
        for i in range(len(evens))
    ]
    n = len(evens)
    ck(
        all(
            (
                schur[i][j] == schur[j][i] == schur[n - 1 - i][n - 1 - j]
                for i in range(n)
                for j in range(n)
            )
        ),
        'all((schur[i][j] == schur[j][i] == schur[n - 1 - i][n - 1 - j] for i in range(n) for j in range(n)))',
    )
    ratios = [
        schur[i][i + 1] ** 2 / (schur[i][i] * schur[i + 1][i + 1]) for i in range(n - 1)
    ]
    print(
        json.dumps(
            dict(
                test='binary_schur',
                h=h,
                diagonal=[str(schur[i][i]) for i in range(min(n, 3))],
                neighbor_ratios=[str(x) for x in ratios[:3]],
                toeplitz_up_to_diagonal=all((x == ratios[0] for x in ratios)),
            )
        ),
        flush=True,
    )
    if h >= 6:
        ck(ratios[0] != ratios[1], 'ratios[0] != ratios[1]')
    return schur


def raw_price(anchor, h, result):
    left, right, pairs, s, t = result
    q = F(2, 3)
    d = 6 + anchor + anchor.bit_count() % 2
    z = 3 * q**d
    S = T = E = 0
    for j in range(anchor):
        dj = 6 + j + j.bit_count() % 2
        E = 3**dj * E + (1 << T)
        S += dj
        T += 1 + 7 + j + (j + 1).bit_count() % 2
    expect = T + d * (h - 1) - 1
    forms = []
    for a, b in pairs:
        ae, be = (evaluate(a, z), evaluate(b, z))
        U, V = (3**S * ae, E * ae + 2 ** (T - d) * be)
        den = lcm(U.denominator, V.denominator)
        integers = [int(U * den), int(V * den)]
        g = gcd(*integers)
        u, v = [x // g for x in integers]
        ck(den % 2 and g % 2 and u % 2, 'den % 2 and g % 2 and u % 2')
        forms.append((u, v))
    cross = forms[0][0] * forms[1][1] - forms[1][0] * forms[0][1]
    ck(val(cross) == expect + 1, 'val(cross) == expect + 1')
    print(
        json.dumps(
            dict(
                test='raw_price',
                anchor=anchor,
                h=h,
                W=expect,
                norm_bits=[(abs(u) + abs(v)).bit_length() for u, v in forms],
                margins=[expect - log2(abs(u) + abs(v)) for u, v in forms],
                positive=[u > 0 and v > 0 for u, v in forms],
            )
        ),
        flush=True,
    )


def main():
    for h in range(1, 17):
        result = endpoint(h)
        if h in (4, 8, 16):
            raw_price(64, h, result)
    for h in (24, 32, 40):
        result = endpoint(h)
        raw_price(64, h, result)
    for h in (4, 6, 8, 16):
        binary_schur(h)
    for h in (4, 8):
        endpoint(h, F(2, 5))


def replay():
    main()
