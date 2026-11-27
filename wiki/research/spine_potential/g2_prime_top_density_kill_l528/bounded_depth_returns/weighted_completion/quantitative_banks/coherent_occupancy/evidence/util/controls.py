"""Exact witnesses for source scope and approximation cost.

All computations concern finite objects. The infinite deductions are proved on the owning mathematical pages.
"""
from __future__ import annotations

from fractions import Fraction as F
from math import gcd, log2

from .checks import need


def code(x, depth=3):
    value = 0
    for j in range(depth):
        lo = (x * 3**j).__floor__()
        hi = (x * 3 ** (j + 1)).__floor__()
        value |= (hi - 3 * lo) % 2 << j
    return value


def pair_mass():
    delta = F(14, 27)
    boundaries = {F(0), F(1)}
    for n, a in ((1, F(0)), (2, delta)):
        for j in range(-2, 82):
            t = (F(j, 27) - a) / n
            if 0 < t < 1:
                boundaries.add(t)
    bs = sorted(boundaries)
    result = sum(
        (b - a for a, b in zip(bs, bs[1:]) if code((a + b) / 2) == code(a + b + delta)),
        F(0),
    )
    need(result == F(8, 27), 'controls: result == F(8, 27)')
    fiber = [
        j
        for j in range(27)
        if code((F(j) + F(1, 4)) / 27) == code(2 * (F(j) + F(1, 4)) / 27 + delta)
    ]
    need(len(fiber) == 11, 'controls: len(fiber) == 11')
    return dict(
        offset=str(delta),
        full_period=str(result),
        conditional_fiber=fiber,
        conditional_mass='11/27',
    )


def repetition():
    P, Q, D = (243, 128, 115)
    word = [0, 1, 1] * 10
    N = len(word)
    modulus = Q**N
    y = (
        sum((D * s * Q**i * pow(P, -i - 1, modulus) for i, s in enumerate(word)))
        % modulus
    )
    y += modulus * ((107 - y) * pow(modulus, -1, 115) % 115)
    z = (36 * y - 172) // 115
    need(
        z >= 2 and 115 * z + 172 == 36 * y,
        'controls: z >= 2 and 115 * z + 172 == 36 * y',
    )
    ys, zs = ([y], [z])
    for s in word:
        need(ys[-1] % Q == s, 'controls: ys[-1] % Q == s')
        ys.append((P * ys[-1] - D * s) // Q)
        zz = zs[-1]
        parity = '1101110' if s == 0 else '1110110'
        x = zz - 1
        for b in parity:
            need(x % 2 == int(b), 'controls: x % 2 == int(b)')
            x = (3 * x + 1) // 2 if int(b) else x // 2
        zs.append(x + 1)
        need(
            115 * zs[-1] + 172 == 36 * ys[-1],
            'controls: 115 * zs[-1] + 172 == 36 * ys[-1]',
        )
    A = P**3 - Q**3
    B = 172 * P**2 + 136 * P * Q + 136 * Q**2
    g = gcd(A, B)
    need(
        g == 1 and (A, B) == (12251755, 16614796),
        'controls: g == 1 and (A, B) == (12251755, 16614796)',
    )
    value = A * z + B
    need(value == Q**3 * (zs[3] - zs[0]), 'controls: value == Q ** 3 * (zs[3] - zs[0])')
    need(value > 0 and value % Q**9 == 0, 'controls: value > 0 and value % Q ** 9 == 0')
    precision = 63
    need(A + B < 2**25, 'controls: A + B < 2 ** 25')
    nu = (value & -value).bit_length() - 1
    return dict(
        word='011' * 10,
        source_y=str(y),
        source_z=str(z),
        A=A,
        B=B,
        gcd=g,
        certified_precision=precision,
        certified_l1_surplus=precision - log2(A + B),
        actual_valuation=nu,
        evaluation=str(value),
        evaluated_integer_surplus=nu - log2(value),
    )


def clock(M, base=3):
    rows = []
    for s in range(M + 1):
        a = 0
        while F(base**a * 3, 2) < 2**s:
            a += 1
        rows.append((a, F(base**a, 2**s)))
    return rows


def approximation_price():
    out = []
    for M in (4, 8, 12):
        rs = clock(M)
        best = None
        for q in range(1, 2**M):
            vals = []
            for _, r in rs:
                x = q * r
                m = (2 * x.numerator + x.denominator) // (2 * x.denominator)
                vals.append(abs(x - m))
            total = sum(vals, F(0))
            if best is None or total < best[0]:
                best = (total, q)
        need(best[0] >= F(1, 3), 'controls: best[0] >= F(1, 3)')
        exact = [2**M * r for _, r in rs]
        need(
            all((x.denominator == 1 for x in exact)),
            'controls: all((x.denominator == 1 for x in exact))',
        )
        out.append(
            dict(
                M=M,
                best_error_below_period=str(best[0]),
                attaining_q=best[1],
                exact_q=2**M,
            )
        )
    rows = clock(12, base=5)
    for (a, r), (b, s) in zip(rows, rows[1:]):
        need(
            b - a in (0, 1) and 2 * s == 5 ** (b - a) * r,
            'controls: b - a in (0, 1) and 2 * s == 5 ** (b - a) * r',
        )
    return out


def controls():
    for p, q in ((243, 128), (3, 2), (3125, 128)):
        lam = F(p, q)
        need(
            p - (p + q) * lam + q * lam**2 == 0,
            'controls: p - (p + q) * lam + q * lam ** 2 == 0',
        )
    filter_pairs = []
    for base in (3, 5):
        p, q = (base**5, 128)
        e0, e1 = (4 * base**3 + 64, 8 * base**2 + 64)
        affine = [
            (F(1), F(0)),
            (F(p, q), F(e0, q)),
            (F(p * p, q * q), F(p * e0 + q * e1, q * q)),
        ]
        weights = (p, -p - q, q)
        pair = tuple(
            (sum((w * row[j] for w, row in zip(weights, affine))) for j in range(2))
        )
        need(pair == (0, e1 - e0), 'controls: pair == (0, e1 - e0)')
        g = gcd(int(pair[0]), int(pair[1]))
        primitive = [int(x) // g for x in pair]
        nu = (abs(int(pair[1])) & -abs(int(pair[1]))).bit_length() - 1
        vg = (g & -g).bit_length() - 1
        need(
            primitive == [0, -1] and nu - vg == 0,
            'controls: primitive == [0, -1] and nu - vg == 0',
        )
        filter_pairs.append(
            dict(
                base=base,
                pair=list(map(str, pair)),
                full_content=g,
                primitive=primitive,
                primitive_precision=nu - vg,
            )
        )
    signed_cycles = []
    for start in (5, 17):
        orbit = [start]
        x = start
        for _ in range(30):
            x = (3 * x - 1) // 2 if x % 2 else x // 2
            if x == start:
                break
            orbit.append(x)
        need(x == start, 'controls: x == start')
        signed_cycles.append(orbit)
    need(3 * (1 // 2) + 1 % 2 == 1, 'controls: 3 * (1 // 2) + 1 % 2 == 1')
    for y in range(2, 100):
        need(3 * (y // 2) + y % 2 > y, 'controls: 3 * (y // 2) + y % 2 > y')
    return dict(
        signed_cycles=signed_cycles,
        source_null_filter='(P,-P-Q,Q) vanishes at P/Q',
        full_filter_pairs=filter_pairs,
        denominator_two_fixed_point=1,
    )


def run():
    out = dict(
        pair=pair_mass(),
        repetition=repetition(),
        rational_approximation=approximation_price(),
        controls=controls(),
    )
    need(
        F(239, 729) + F(1, 50) + F(1, 25) < F(2, 5),
        'controls: F(239, 729) + F(1, 50) + F(1, 25) < F(2, 5)',
    )
    need(
        F(2, 5) - F(239, 729) == F(263, 3645),
        'controls: F(2, 5) - F(239, 729) == F(263, 3645)',
    )
    out['paid_six_layer_bound'] = str(F(239, 729) + F(1, 50) + F(1, 25))
    return out
