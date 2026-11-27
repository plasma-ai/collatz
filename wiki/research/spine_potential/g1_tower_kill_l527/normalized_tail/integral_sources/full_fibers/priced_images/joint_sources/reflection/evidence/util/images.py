"""Full two-contact coefficient kernel and its legal odd value image."""

from .checks import ck
import json
from fractions import Fraction as F
from math import gcd, lcm, log2
from flint import fmpz, fmpz_mat

xi = F(2, 3)


def v2(n):
    if not n:
        return None
    return (abs(n) & -abs(n)).bit_length() - 1


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def gauss(a, b):
    while True:
        na, nb = (sum((x * x for x in a)), sum((x * x for x in b)))
        if nb < na:
            a, b, na, nb = (b, a, nb, na)
        q = nearest(F(sum((x * y for x, y in zip(a, b))), na))
        if q == 0:
            return (a, b)
        b = [y - q * x for x, y in zip(a, b)]


def positive(a, b):
    det = a[0] * b[1] - a[1] * b[0]
    sx, sy = (abs(a[0]) + abs(b[0]), abs(a[1]) + abs(b[1]))
    cx, cy = (F(sx + 2, 2), F(sy + 2, 2))
    aa = nearest((cx * b[1] - cy * b[0]) / det)
    bb = nearest((a[0] * cy - a[1] * cx) / det)
    u, v = (aa * a[0] + bb * b[0], aa * a[1] + bb * b[1])
    ck(
        u > 0 and v > 0 and (u + v <= sx + sy + 4),
        'u > 0 and v > 0 and (u + v <= sx + sy + 4)',
    )
    return (u, v)


def source_bank(cap, anchor):
    mod = 1 << cap
    bigmod = fmpz(mod)
    inverse3 = fmpz(pow(3, -1, mod))
    S, T, E = (0, 0, 0)
    rho = 0
    j = 0
    info = None
    while T < cap:
        d = 6 + j + j.bit_count() % 2
        if j == anchor:
            info = (S, T, E, d)
        inverse = int(pow(inverse3, S + d, bigmod))
        rho = (rho - (1 << T) * inverse) % mod
        E = 3**d * E + (1 << T)
        S += d
        nd = 7 + j + (j + 1).bit_count() % 2
        T += 1 + nd
        j += 1
    ck(info is not None, 'info is not None')
    return (rho, info)


def run(anchor, h):
    C = [0]
    total = 0
    for k in range(1, h + 1):
        total += (k - 1).bit_count() % 2
        C.append(k * (k - 1) // 2 - total)
    g = [F(1, 2)] + [F(2 ** (k - 1)) * xi ** C[k] for k in range(1, h + 1)]
    eq = []
    for n in range(h):
        row = [F(0)] * (2 * h + 2)
        row[h + 1 + n] = 1
        for j in range(n):
            row[j] = -g[n - j]
        eq.append(row)
    for n in range(h):
        row = [F(0)] * (2 * h + 2)
        row[h + 1 + h - n] = 1
        for j in range(h - n, h + 1):
            k = j + n - h
            row[j] = g[k] / 9**k
        eq.append(row)
    rows = []
    for row in eq:
        den = lcm(*(F(x).denominator for x in row))
        vals = [int(x * den) for x in row]
        content = gcd(*vals)
        rows.append([v // content for v in vals])
    basis, nullity = fmpz_mat(rows).nullspace()
    ck(nullity == 2, 'nullity == 2')
    coeff = []
    for j in range(nullity):
        vec = [int(basis[k, j]) for k in range(2 * h + 2)]
        common = gcd(*vec)
        vec = [v // common for v in vec]
        ck(
            all((sum((x * y for x, y in zip(row, vec))) == 0 for row in rows)),
            'all((sum((x * y for x, y in zip(row, vec))) == 0 for row in rows))',
        )
        coeff.append(vec)

    def reflect(vec):
        out = [F(0)] * (2 * h + 2)
        for j in range(h + 1):
            factor = F(3) ** (h - 2 * j)
            out[h - j] = -factor * vec[j]
            out[h + 1 + h - j] = factor * (F(vec[j], 2) + vec[h + 1 + j])
        return out

    characters = []
    for sign in (1, -1):
        for vec in coeff:
            reflected = reflect(vec)
            ck(reflect(reflected) == vec, 'reflect(reflected) == vec')
            ck(
                all(
                    (sum((x * y for x, y in zip(row, reflected))) == 0 for row in rows)
                ),
                'all((sum((x * y for x, y in zip(row, reflected))) == 0 for row in rows))',
            )
            candidate = [x + sign * y for x, y in zip(vec, reflected)]
            if any(candidate):
                den = lcm(*(F(x).denominator for x in candidate))
                integers = [int(x * den) for x in candidate]
                content = gcd(*integers)
                integers = [x // content for x in integers]
                ck(
                    reflect(integers) == [sign * x for x in integers],
                    'reflect(integers) == [sign * x for x in integers]',
                )
                characters.append(integers)
                break
    ck(len(characters) == 2, 'len(characters) == 2')
    coeff = characters
    cap = 30000
    rho, (S, T, E, d) = source_bank(cap, anchor)
    ck(
        anchor & anchor - 1 == 0 and (anchor.bit_length() - 1) % 2 == 0,
        'anchor & anchor - 1 == 0 and (anchor.bit_length() - 1) % 2 == 0',
    )
    ck(h <= anchor, 'h <= anchor')
    for k in range(h):
        ck(
            6 + anchor + k + (anchor + k).bit_count() % 2 == d + k - k.bit_count() % 2,
            '6 + anchor + k + (anchor + k).bit_count() % 2 == d + k - k.bit_count() % 2',
        )
        ck(
            6 + anchor - 1 - k + (anchor - 1 - k).bit_count() % 2
            == d - k - 2 + k.bit_count() % 2,
            '6 + anchor - 1 - k + (anchor - 1 - k).bit_count() % 2 == d - k - 2 + k.bit_count() % 2',
        )
    mod = 1 << cap
    forms, records = ([], [])
    for character, vec in zip(('plus', 'minus'), coeff):
        weights = [(1 << d * k) * 3 ** (d * (h - k)) for k in range(h + 1)]
        ae = sum((vec[k] * weights[k] for k in range(h + 1)))
        be = sum((vec[h + 1 + k] * weights[k] for k in range(h + 1)))
        U = 3**S * ae
        V = E * ae + (1 << T - d) * be
        content = gcd(U, V)
        U, V = (U // content, V // content)
        W = v2((U * rho + V) % mod)
        ck(W is not None and W < cap, 'W is not None and W < cap')
        forms.append((U, V))
        records.append(
            dict(
                character=character,
                W=W,
                norm_bits=(abs(U) + abs(V)).bit_length(),
                content_v2=v2(content),
                content_log2=log2(content),
            )
        )
    (u0, v0), (u1, v1) = forms
    det = u0 * v1 - u1 * v0
    ck(det and u0 % 2 and u1 % 2, 'det and u0 % 2 and u1 % 2')
    index = v2(det)
    modulus = 1 << index
    residue = v0 * pow(u0, -1, modulus) % modulus
    ck((v1 - u1 * residue) % modulus == 0, '(v1 - u1 * residue) % modulus == 0')
    a, b = gauss([1, residue], [0, modulus])
    U, V = positive(a, b)
    W = v2((U * rho + V) % mod)
    ck(
        W is not None and W < cap and ((V - U * residue) % modulus == 0),
        'W is not None and W < cap and ((V - U * residue) % modulus == 0)',
    )
    lift0 = F(U * v1 - V * u1, det)
    lift1 = F(u0 * V - v0 * U, det)
    ck(
        lift0.denominator % 2 and lift1.denominator % 2,
        'lift0.denominator % 2 and lift1.denominator % 2',
    )
    ck(
        lift0 * u0 + lift1 * u1 == U and lift0 * v0 + lift1 * v1 == V,
        'lift0 * u0 + lift1 * u1 == U and lift0 * v0 + lift1 * v1 == V',
    )
    threshold = {(16, 8): 205, (64, 16): 1812, (64, 32): 2380}[anchor, h]
    ck((U + V) * (1 << threshold) < 1 << W, '(U + V) * (1 << threshold) < 1 << W')
    ck(
        index == min((r['W'] for r in records)) + 1,
        "index == min((r['W'] for r in records)) + 1",
    )
    if (anchor, h) == (64, 32):
        ck(
            records[0]['W'] == 4761 and records[0]['norm_bits'] == 8501,
            "records[0]['W'] == 4761 and records[0]['norm_bits'] == 8501",
        )
    print(
        json.dumps(
            dict(
                anchor=anchor,
                h=h,
                d=d,
                S=S,
                T=T,
                source_forms=records,
                index_v2=index,
                common_precision=min((r['W'] for r in records)),
                image_W=W,
                image_price_bits=(U + V).bit_length(),
                image_saving=W - log2(U + V),
                odd_lift_denominator_bits=[
                    lift0.denominator.bit_length(),
                    lift1.denominator.bit_length(),
                ],
                gauss_basis_bits=[
                    sum((abs(x) for x in a)).bit_length(),
                    sum((abs(x) for x in b)).bit_length(),
                ],
            )
        ),
        flush=True,
    )


def replay():
    for args in ((16, 8), (64, 16), (64, 32)):
        run(*args)
