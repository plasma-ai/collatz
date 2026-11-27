"""First test of a prescribed repunit inverse factor, with both sign choices.

No cycle census: only Q^u1 | 2^E0+s1, w1=1, nearest combined
clock u, and the product of the two least inverses is considered.
All admissions and every mathematical filter use exact integers.
"""
from __future__ import annotations

import json
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from math import gcd
from pathlib import Path

from checks import check

OUT = Path(__file__).resolve().parent.parent / 'output'


def v2(n):
    check(n, 'n')
    n = abs(n)
    return (n & -n).bit_length() - 1


def decode(Q, s, h, u, E, z):
    A = 2**h
    B = Q - A
    if (A**u * z - s) % B:
        return ('bank', None)
    m0 = (A**u * z - s) // B
    if m0 <= 0 or m0 % 2 == 0:
        return ('source', None)
    X, Y = (2 ** (h * u + E), Q**u)
    m1 = (Y * z - s) // (B * 2**E)
    c = s * (m0 - m1)
    Su = (Y - A**u) // B
    Sv = Su + c * (X + Y)
    letters = []
    S = Sv
    N = h * u + E
    for v in range(u, 1, -1):
        residual = S - Q ** (v - 1)
        if residual <= 0:
            return ('nonpositive_residual', None)
        k = v2(residual)
        if k < h or N - k < h * (v - 1):
            return ('letter', None)
        letters.append(k)
        N -= k
        S = residual >> k
    if S != 1 or h > N:
        return ('final_numerator', None)
    letters.append(N)
    word = [h] * (u - 1) + [h + E] + letters
    m = m0
    banks = []
    for k in word:
        banks.append(m)
        num = Q * m + s
        check(v2(num) == k, 'v2(num) == k')
        m = num >> k
        check(m > 0 and gcd(m, 2 * Q) == 1, 'm > 0 and gcd(m, 2 * Q) == 1')
    check(m == m0, 'm == m0')
    return ('cycle', dict(source=m0, word=word, banks=banks))


def nearest_u(Q, A, E0, s):
    with localcontext() as ctx:
        ctx.prec = 60
        t = Decimal(2 * E0) * Decimal(2).ln() / (Decimal(Q) / Decimal(A)).ln()
        u = int(t)
    while Q**u > A**u * 2 ** (2 * E0):
        u -= 1
    while Q ** (u + 1) < A ** (u + 1) * 2 ** (2 * E0):
        u += 1
    return u if s == 1 else u + 1


def run():
    out = {
        'domain': dict(
            depths=list(range(1, 9)),
            floors=[1, 2],
            u1=list(range(1, 5)),
            multipliers=list(range(1, 64, 2)),
            E0_cap=8192,
            d1_cap=128,
        ),
        'counts': {},
        'exact_examples': [],
        'cycles': [],
    }
    for name, q, s in [('native', 3, 1), ('neg3', 3, -1), ('five', 5, 1)]:
        stats = Counter()
        minima = {}
        for d in range(1, 9):
            Q = q**d
            for h in (1, 2):
                A = 2**h
                B = Q - A
                if B <= 0:
                    continue
                for u1 in range(1, 5):
                    Y1 = Q**u1
                    for s1 in (-1, 1):
                        s2 = s * s1
                        base = (q - 1) * q ** (d * u1 - 1) // (2 if s1 == 1 else 1)
                        for r in range(1, 64, 2):
                            E0 = base * r
                            if E0 < 2 or (128 if d == 1 else 8192) < E0:
                                continue
                            H0 = 2**E0
                            H = H0 * H0
                            check((H0 + s1) % Y1 == 0, '(H0 + s1) % Y1 == 0')
                            z1 = (H0 + s1) // Y1
                            check(0 < z1 < H0 and z1 % 2, '0 < z1 < H0 and z1 % 2')
                            stats['repunit_inputs'] += 1
                            u = nearest_u(Q, A, E0, s)
                            u2 = u - u1
                            if u2 <= u1:
                                continue
                            Y = Q**u
                            X = A**u * H
                            window = (
                                Y < X <= (Q + 1) ** u
                                if s == 1
                                else (Q - 1) ** u <= X < Y
                            )
                            if not window:
                                continue
                            stats['combined_clocks'] += 1
                            Y2 = Q**u2
                            z2 = s2 * pow(Y2, -1, H0) % H0
                            w2 = (Y2 * z2 - s2) // H0
                            z = z1 * z2
                            exact = v2(Y * z - s) == 2 * E0
                            check(
                                exact == ((s2 + s1 * w2) % (2 * H0) == 0),
                                'exact == ((s2 + s1 * w2) % (2 * H0) == 0)',
                            )
                            Znum = (H - 1) * Q ** (u - 1) * (Q + A * H)
                            Zden = abs(X * X - Y * Y)
                            small = z * Zden <= Znum
                            bank = (A**u * z - s) % B == 0
                            stats['small_without_bit'] += int(small)
                            stats['bank_without_bit'] += int(bank)
                            key = f'd={d}'
                            ratio = Fraction(z * Zden, Znum)
                            if key not in minima or ratio < minima[key][0]:
                                minima[key] = (ratio, [h, u1, u2, s1, E0])
                            if not exact:
                                continue
                            stats['exact_bit'] += 1
                            check(
                                z == s * pow(Y, -1, H) % H, 'z == s * pow(Y, -1, H) % H'
                            )
                            v = (w2 + s) // (2 * H0)
                            check(w2 + s == 2 * H0 * v, 'w2 + s == 2 * H0 * v')
                            check(
                                Y2 * z2 == 2 * v * H0**2 - s * H0 + s2,
                                'Y2 * z2 == 2 * v * H0 ** 2 - s * H0 + s2',
                            )
                            W = 2 * v * (H0 + s1) - s
                            check(
                                Y * z == s + H * W and W % 2,
                                'Y * z == s + H * W and W % 2',
                            )
                            check(bank == (W % B == 0), 'bank == (W % B == 0)')
                            entry = dict(
                                d=d,
                                h=h,
                                u1=u1,
                                u2=u2,
                                s1=s1,
                                E0=E0,
                                v=v,
                                small=small,
                                bank=bank,
                            )
                            out['exact_examples'].append(dict(system=name, **entry))
                            stats['exact_and_small'] += int(small)
                            if not small or not bank:
                                continue
                            stats['arithmetic_pass'] += 1
                            verdict, cycle = decode(Q, s, h, u, 2 * E0, z)
                            stats['decoder_' + verdict] += 1
                            if cycle:
                                out['cycles'].append(
                                    dict(system=name, **entry, cycle=cycle)
                                )
        out['counts'][name] = dict(stats)
        out.setdefault('min_ratio', {})[name] = {
            k: dict(
                numerator=x[0].numerator, denominator=x[0].denominator, parameters=x[1]
            )
            for k, x in minima.items()
        }
        print(name, dict(stats), flush=True)
    (OUT / 'repunit_factors.json').write_text(json.dumps(out, indent=2) + '\n')
    print('exact examples', out['exact_examples'], flush=True)


if __name__ == '__main__':
    import sys

    sys.set_int_max_str_digits(0)
    run()
