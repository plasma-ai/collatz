"""Actual complementary boundaries, with full-bank evaluated prices."""

from .checks import ck
import json
from fractions import Fraction as F
from math import gcd, lcm, log2
from .endpoints import exponent, solve, evaluate, convolve, val
from .images import source_bank, gauss, positive


def exponents(h, complement):
    return [k * k - exponent(k) if complement else exponent(k) for k in range(h + 1)]


def boundary(anchor, h):
    q = F(2, 3)
    trailing = (anchor & -anchor).bit_length() - 1
    oddpart = anchor >> trailing
    forward = 1 - oddpart.bit_count() % 2
    backward = ((oddpart - 1).bit_count() + trailing) % 2
    scale = anchor + 7
    ck(h <= 1 << trailing, 'h <= 1 << trailing')
    for k in range(h):
        actualf = 6 + anchor + k + (anchor + k).bit_count() % 2
        actualb = 6 + anchor - 1 - k + (anchor - 1 - k).bit_count() % 2
        tau = k.bit_count() % 2
        ck(
            actualf == scale + k - (tau ^ forward),
            'actualf == scale + k - (tau ^ forward)',
        )
        ck(
            actualb == scale - k - 2 + (tau ^ backward),
            'actualb == scale - k - 2 + (tau ^ backward)',
        )
    ef, eb = (exponents(h, forward), exponents(h, backward))
    mf, mb = ([q**e for e in ef], [q**e for e in eb])
    rows = [
        [mf[n - j] if n > j else mb[j - n] for j in range(1, h)] for n in range(1, h)
    ]
    rhs = [[-mf[n], -mb[h - n]] for n in range(1, h)]
    sol = solve(rows, rhs)
    left = [F(1)] + [r[0] for r in sol] + [F(0)]
    right = [F(0)] + [r[1] for r in sol] + [F(1)]
    if forward == backward:
        ck(right == left[::-1], 'right == left[::-1]')
        avectors = [
            [x - y for x, y in zip(left, right)],
            [x + y for x, y in zip(left, right)],
        ]
        names = ['plus', 'minus']
    else:
        avectors, names = ([left, right], ['left', 'right'])
    pairs = []
    for a in avectors:
        b = (
            [F(0)]
            + [sum((a[j] * mf[n - j] / 2 for j in range(n))) for n in range(1, h)]
            + [-a[h] / 2]
        )
        ck(
            all(
                (
                    b[n] + sum((a[j] * mb[j - n] / 2 for j in range(n, h + 1))) == 0
                    for n in range(1, h)
                )
            ),
            'all((b[n] + sum((a[j] * mb[j - n] / 2 for j in range(n, h + 1))) == 0 for n in range(1, h)))',
        )
        pairs.append((a, b))
    c0, c1 = (convolve(pairs[0][0], pairs[1][1]), convolve(pairs[1][0], pairs[0][1]))
    cross = [x - y for x, y in zip(c0, c1)]
    ck(
        all((x == 0 for i, x in enumerate(cross) if i != h)) and cross[h],
        'all((x == 0 for i, x in enumerate(cross) if i != h)) and cross[h]',
    )
    cap = (anchor + 8) * (anchor + 8) // 2 + (anchor + 7) * h + 1024
    rho, (S, T, E, d) = source_bank(cap, anchor)
    z = 3 * q**scale
    forms, record = ([], [])
    for name, (a, b) in zip(names, pairs):
        ae, be = (evaluate(a, z), evaluate(b, z))
        U, V = (3**S * ae, E * ae + (1 << T - d) * be)
        den = lcm(U.denominator, V.denominator)
        uu, vv = (int(U * den), int(V * den))
        content = gcd(uu, vv)
        u, v = (uu // content, vv // content)
        W = val((u * rho + v) % (1 << cap))
        ck(W is not None and W < cap, 'W is not None and W < cap')
        forms.append((u, v))
        record.append(
            dict(
                name=name,
                W=W,
                price_bits=(abs(u) + abs(v)).bit_length(),
                evaluated_normalization_v2=val(F(content, den)),
                first_coordinate_v2=val(u),
            )
        )
    (u0, v0), (u1, v1) = forms
    determinant = u0 * v1 - u1 * v0
    delta = val(determinant)
    ck(
        determinant and u0 % 2 and u1 % 2 and (delta >= min((x['W'] for x in record))),
        "determinant and u0 % 2 and u1 % 2 and (delta >= min((x['W'] for x in record)))",
    )
    modulus = 1 << delta
    residue = v0 * pow(u0, -1, modulus) % modulus
    ck((v1 - u1 * residue) % modulus == 0, '(v1 - u1 * residue) % modulus == 0')
    basis = gauss([1, residue], [0, modulus])
    u, v = positive(*basis)
    W = val((u * rho + v) % (1 << cap))
    lifts = [F(u * v1 - v * u1, determinant), F(u0 * v - v0 * u, determinant)]
    ck(
        all((x.denominator % 2 for x in lifts)),
        'all((x.denominator % 2 for x in lifts))',
    )
    ck(
        lifts[0] * u0 + lifts[1] * u1 == u and lifts[0] * v0 + lifts[1] * v1 == v,
        'lifts[0] * u0 + lifts[1] * u1 == u and lifts[0] * v0 + lifts[1] * v1 == v',
    )
    ck(u > 0 and v > 0 and (u + v < 1 << W), 'u > 0 and v > 0 and (u + v < 1 << W)')
    saving_bound = {
        (16, 8): 205,
        (32, 16): 656,
        (64, 32): 2380,
        (48, 8): 957,
        (96, 16): 3401,
        (192, 32): 13066,
    }[anchor, h]
    ck((u + v) * (1 << saving_bound) < 1 << W, '(u + v) * (1 << saving_bound) < 1 << W')
    print(
        json.dumps(
            dict(
                anchor=anchor,
                h=h,
                scale=scale,
                actual_depth=d,
                forward='complement' if forward else 'tau',
                backward='complement' if backward else 'tau',
                source_forms=record,
                delta=delta,
                combined_W=W,
                combined_price_bits=(u + v).bit_length(),
                saving=W - log2(u + v),
                exact_saving_lower_bound=saving_bound,
                lift_denominator_bits=[x.denominator.bit_length() for x in lifts],
                cross_coefficient_v2=val(cross[h]),
            )
        ),
        flush=True,
    )


def replay():
    for args in ((16, 8), (32, 16), (64, 32), (48, 8), (96, 16), (192, 32)):
        boundary(*args)
