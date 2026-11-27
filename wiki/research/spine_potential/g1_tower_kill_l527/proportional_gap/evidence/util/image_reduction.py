"""Exact ordinary reduction in the actual source image, with no digit-defined lattice."""

from __future__ import annotations

import math

from flint import fmpz, fmpz_mat

from .core import bank, vp
from .exact import require
from .image_exterior import data


def norm2(v):
    return sum(x * x for x in v)


def determinant(u, v):
    return u[0] * v[1] - u[1] * v[0]


def gauss(u, v):
    u = list(map(fmpz, u))
    v = list(map(fmpz, v))
    d = abs(determinant(u, v))
    while True:
        if norm2(v) < norm2(u):
            u, v = (v, u)
        num = sum((x * y for x, y in zip(u, v)))
        den = norm2(u)
        q = (2 * num + den) // (2 * den)
        v = [x - q * y for x, y in zip(v, u)]
        if norm2(u) <= norm2(v):
            break
    require(abs(determinant(u, v)) == d, 'abs(determinant(u, v)) == d')
    require(
        2 * abs(sum((x * y for x, y in zip(u, v)))) <= norm2(u) <= norm2(v),
        '2 * abs(sum((x * y for x, y in zip(u, v)))) <= norm2(u) <= norm2(v)',
    )
    return (list(map(int, u)), list(map(int, v)))


def run(h, a=3, eta=1):
    rec, rows, K = data(h, a, eta, raw=True)
    I = fmpz_mat(rows)
    det = abs(int(I.det()))
    lead = math.gcd(rows[0][0], rows[1][0])
    common = math.gcd(*(x for row in rows for x in row))
    index = lead // common
    C = fmpz_mat(
        [[rows[i][1] % lead] + [int(i == j) for j in range(2)] for i in range(2)]
        + [[lead, 0, 0]]
    )
    H = C.hnf()
    Br = [[int(H[i, j]) for j in range(1, 3)] for i in range(3) if H[i, 0] == 0]
    B = fmpz_mat(Br)
    require(abs(int(B.det())) == index, 'abs(int(B.det())) == index')
    NI = B * I
    Nrows = [[int(NI[i, j]) for j in range(2)] for i in range(2)]
    u, v = gauss(*rows)
    b1, b2 = gauss(*Nrows)
    require(
        all(x[1] % lead == 0 for x in (b1, b2)),
        'all((x[1] % lead == 0 for x in (b1, b2)))',
    )
    separation = norm2(b1) > 2 * det
    e = 2 * h * h + 29 * h + 60
    conservative_index = a**e
    C3 = fmpz_mat(
        [
            [rows[i][1] % conservative_index] + [int(i == j) for j in range(2)]
            for i in range(2)
        ]
        + [[conservative_index, 0, 0]]
    )
    H3 = C3.hnf()
    B3 = fmpz_mat([[H3[i, j] for j in range(1, 3)] for i in range(3) if H3[i, 0] == 0])
    require(
        abs(int(B3.det())) == conservative_index,
        'abs(int(B3.det())) == conservative_index',
    )
    N3 = B3 * I
    b31, b32 = gauss(*[[int(N3[i, j]) for j in range(2)] for i in range(2)])
    separation3 = norm2(b31) > 2 * det
    ct = math.gcd(*u)
    pr = [x // ct for x in u]
    if pr[0] < 0:
        pr = [-x for x in pr]
    Vlower = K - vp(ct, 2)
    Hbits = sum(map(abs, pr)).bit_length()
    precision = Vlower + 64
    rho = bank(a, eta, 10, precision)
    ev = (pr[0] * rho + pr[1]) % (1 << precision)
    require(ev and vp(ev, 2) >= Vlower, 'ev and vp(ev, 2) >= Vlower')
    root_integer = pr[0] != 0 and pr[1] % pr[0] == 0
    outside = bool(u[1] % lead)
    require(not outside or not root_integer, 'not outside or not root_integer')
    if separation:
        require(outside, 'outside')
    out = dict(
        test='source_image_ordinary_escape',
        h=h,
        a=a,
        eta=eta,
        K=K,
        image_det_log=math.log2(det),
        bad_index_log=math.log2(index),
        bad_min_log=math.log2(norm2(b1)) / 2,
        bad_deficit=(math.log2(det) + math.log2(index) - math.log2(norm2(b1))) / 2,
        conservative_bad_deficit=(
            math.log2(det) + math.log2(conservative_index) - math.log2(norm2(b31))
        )
        / 2,
        conservative_exact_separation=separation3,
        exact_separation=separation,
        primitive_lower=Vlower,
        primitive_value=vp(ev, 2),
        primitive_norm_bits=Hbits,
        primitive_margin=Vlower - Hbits,
        primitive_leading_v3=vp(pr[0], 3) if pr[0] else None,
        primitive_constant_v3=vp(pr[1], 3) if pr[1] else None,
        integer_root=root_integer,
        outside_leading_filter=outside,
        raw_content_v2=vp(ct, 2),
        raw_content_odd_bits=(ct // 2 ** vp(ct, 2)).bit_length(),
    )
    return (out, pr)
