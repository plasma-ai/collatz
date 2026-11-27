"""Literal S-microclock tests for pure and translated ordinary donors.

These use the two-phase table for S itself.
Only exact affine identities at two full-letter boundaries certify capture.
"""

from common import require, OUTPUT, ASSETS
import json
import sys
from common import inverse, counts
from fractions import Fraction as F


def move(x, p, a, c, two):
    bit = x & 1
    if p == 0:
        A, B, pp = (3, 1, 0) if bit else (1, 0, 1)
    else:
        A, B, pp = (1, -1, 0) if bit else (3, 0, 0)
    return ((A * x + B) // 2, pp, a + (A == 3), A * c + B * two)


def shifted(H):
    if H % 3 == 0:
        j = H // 3
        return dict(e=j - 1, delta=-3, J='V' + 'UV' * j + 'V', R=F(1, 2))
    if H % 3 == 2:
        j = (H + 1) // 3
        return dict(e=j - 1, delta=-2, J='UV' * j + 'V', R=F(1, 2))
    j = (H - 1) // 3
    return dict(e=j + 1, delta=-2, J='UV' * (j - 1) + 'P' + 'V' * 4, R=F(1, 6))


def validate_shift(H, row):
    e, delta, J = (row['e'], row['delta'], row['J'])
    z = -1 + delta - F(3 ** (H - e), 1 << H + 1)
    for letter in J:
        z = inverse(z, letter)
    require(z == -3, 'z == -3')
    a, b = counts(J)
    D, B = (H + 1 - e - a, b - H - 3)
    shift = (1 + D) // 2
    require(shift == 0, 'shift == 0')
    require(
        F(2) ** (B + 3 * shift) * F(3) ** (D - 2 * shift) == row['R'],
        "F(2) ** (B + 3 * shift) * F(3) ** (D - 2 * shift) == row['R']",
    )
    if H <= 14:
        h, r = (H - 2, (1 << H - 2) - 1)
        A = 9 ** (1 << h) - 1 >> h + 3
        x = F(3 ** (H - e) * A - 1 + delta)
        for letter in J + 'UV' * r:
            x = inverse(x, letter)
            require(x.denominator == 1 and x >= 0, 'x.denominator == 1 and x >= 0')
        require(x == row['R'] * (12 * 8**r) - 3, "x == row['R'] * (12 * 8 ** r) - 3")


def scan(h, A, M, rows):
    H = h + 2
    modulus = 1 << M + 2
    z = (pow(3, H, modulus) * A - 1) % modulus
    za = zc = zp = 0
    target = []
    two = 1
    for t in range(M):
        z, zp, za, zc = move(z, zp, za, zc, two)
        modulus >>= 1
        z %= modulus
        target.append((zp, za, zc))
        two <<= 1
    hits = []
    for e, delta, label in rows:
        modulus = 1 << M + 2
        u = (pow(3, H - e, modulus) * A - 1 + delta) % modulus
        D0 = 3**e * (1 - delta) - 1
        ua = uc = up = 0
        two = 1
        for t, (zp, za, zc) in enumerate(target):
            u, up, ua, uc = move(u, up, ua, uc, two)
            modulus >>= 1
            u %= modulus
            if up == zp == 0 and ua == za + e and (uc == 3**za * D0 + zc):
                hits.append((t + 1, e, delta, label))
                break
            two <<= 1
    return sorted(hits)


if __name__ == '__main__':
    hmax, mult = map(int, sys.argv[1:])
    pure = json.loads((ASSETS / 'pure_donors.json').read_text())
    prec = mult * hmax + 128
    modall = 1 << prec + 8
    A = 1
    records = []
    for h in range(1, hmax + 1):
        A = (A + (A * A << h + 1)) % modall
        if h % 2:
            continue
        H = h + 2
        shifted_row = shifted(H)
        validate_shift(H, shifted_row)
        rows = [(row['e'], 0, 'pure') for row in pure if row['e'] + row['s'] <= H]
        rows.append((shifted_row['e'], shifted_row['delta'], 'translated'))
        hits = scan(h, A, mult * h + 128, rows)
        record = dict(
            h=h,
            first8=next(
                (v for v in hits if v[1] in [1, 2, 3, 4, 6, 7, 9, 10] and (not v[2])),
                None,
            ),
            pure=next((v for v in hits if not v[2]), None),
            translated=next((v for v in hits if v[2]), None),
        )
        records.append(record)
        print(json.dumps(record), flush=True)
    path = OUTPUT / f'windows_{hmax}_{mult}.json'
    path.write_text(json.dumps(records, indent=2) + '\n')
