"""Exact first tests of the actual single-point image and paid kernel bound.

Every returned norm is a certified upper bound, not an assertion that LLL
finds an exact minimum. Joint normalization and the whole bank are retained.
"""

from checks import require
import json
import sys
import time
from functools import cache
from math import gcd, lcm
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3] / 'pade_images/evidence/util'))
from flint import fmpq, fmpz_mat
from kernel import make_kernel, exact_det
from pair import raw_pair
from pade import phi, residue, val2


@cache
def source(h, n, r):
    q = fmpq(3, 2)
    return [
        (
            tuple(
                (
                    sum((fmpq(zs[i]) * q ** (-phi(j - i, h)) for i in range(j + 1)))
                    for j in range(n + 1)
                )
            ),
            tuple(map(fmpq, zs)),
        )
        for zs in make_kernel(h, n, r)
    ]


def vp(x, p):
    require(x, 'exact obligation: x')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


@cache
def single(h, n, r, k):
    raw = [raw_pair(P, Q, k, h) for P, Q in source(h, n, r)]
    den = lcm(*(int(x.denominator) for row in raw for x in row))
    vals = [[int(x * den) for x in row] for row in raw]
    content = gcd(*(x for row in vals for x in row))
    mat = fmpz_mat([[x // content for x in row] for row in vals])
    hn, trans = mat.hnf(transform=True)
    require(
        hn == trans * mat and abs(exact_det(trans)) == 1,
        'exact obligation: hn == trans * mat and abs(exact_det(trans)) == 1',
    )
    zz = [
        [int(hn[i, j]) for j in range(2)]
        for i in range(hn.nrows())
        if any((hn[i, j] for j in range(2)))
    ]
    require(len(zz) == 2, 'exact obligation: len(zz) == 2')
    basis = fmpz_mat(zz)
    red, u = basis.lll(transform=True)
    require(
        red == u * basis and abs(exact_det(u)) == 1,
        'exact obligation: red == u * basis and abs(exact_det(u)) == 1',
    )
    short = [[int(red[i, j]) for j in range(2)] for i in range(2)]
    require(
        short[0][0] * short[1][1] - short[0][1] * short[1][0],
        'exact obligation: short[0][0] * short[1][1] - short[0][1] * short[1][0]',
    )
    norms = [sum(map(abs, row)) for row in short]
    prec = max(1024, 2 * max((x.bit_length() for row in zz for x in row)) + 512)
    bank = residue(3, 1, 1, h, prec)
    mod = 1 << prec
    es = [(a + b * bank) % mod for a, b in zz]
    require(any(es), 'exact obligation: any(es)')
    V = min((vp(e, 2) for e in es if e))
    values = [(a + b * bank) % mod for a, b in short]
    require(all(values), 'exact obligation: all(values)')
    require(
        min((vp(e, 2) for e in values)) == V,
        'exact obligation: min((vp(e, 2) for e in values)) == V',
    )
    det = abs(int(basis.det()))
    g0 = gcd(*(a for a, b in zz))
    g1 = gcd(*(b for a, b in zz))
    min1_lower = det // max((abs(x) for row in short for x in row))
    require(
        min1_lower > 0 and min1_lower <= min(norms),
        'exact obligation: min1_lower > 0 and min1_lower <= min(norms)',
    )
    return dict(
        h=h,
        n=n,
        r=r,
        k=k,
        scale=fmpq(den, content),
        V=V,
        norms=norms,
        hnf=zz,
        short=short,
        value_orders=[vp(e, 2) for e in values],
        det=det,
        det2=vp(det, 2),
        det3=vp(det, 3),
        coordinate_gcds=[g0, g1],
        min1_lower=min1_lower,
    )


def run(h, n, r, k):
    start = time.monotonic()
    j0 = single(h, n, r, k)
    j1 = single(h, n, r, k + 1)
    small = single(h, n - 1, r + 1, k + 1)
    V = max(j0['V'], j1['V'])
    a0, a1 = (1 << V - j0['V'], 1 << V - j1['V'])
    gamma = -a1 * j1['scale'] * fmpq(2 ** (k + 2), 3) / small['scale']
    require(gamma.denominator == 1, 'exact obligation: gamma.denominator == 1')
    gamma = abs(int(gamma))
    bound = a0 * min(j0['norms']) + 2 * gamma * max(small['norms'])
    rows = []
    for P, Q in source(h, n, r):
        pair0 = [a0 * j0['scale'] * v for v in raw_pair(P, Q, k, h)]
        pair1 = [a1 * j1['scale'] * v for v in raw_pair(P, Q, k + 1, h)]
        require(
            all((v.denominator == 1 for v in pair0 + pair1)),
            'exact obligation: all((v.denominator == 1 for v in pair0 + pair1))',
        )
        rows.append(list(map(int, pair0 + pair1)))
    mat = fmpz_mat(rows)
    hn, tr = mat.hnf(transform=True)
    require(
        hn == tr * mat and abs(exact_det(tr)) == 1,
        'exact obligation: hn == tr * mat and abs(exact_det(tr)) == 1',
    )
    ih = [
        [int(hn[i, j]) for j in range(4)]
        for i in range(hn.nrows())
        if any((hn[i, j] for j in range(4)))
    ]
    require(len(ih) == 4, 'exact obligation: len(ih) == 4')
    p = min(j0['short'], key=lambda v: sum(map(abs, v)))
    p = [a0 * x for x in p]

    def coordinates(v, u, w):
        det = u[0] * w[1] - u[1] * w[0]
        require(det, 'exact obligation: det')
        return [
            fmpq(v[0] * w[1] - v[1] * w[0], det),
            fmpq(u[0] * v[1] - u[1] * v[0], det),
        ]

    cc = coordinates(p, ih[0][:2], ih[1][:2])
    require(
        all((x.denominator == 1 for x in cc)),
        'exact obligation: all((x.denominator == 1 for x in cc))',
    )
    z = [int(cc[0]) * ih[0][j] + int(cc[1]) * ih[1][j] for j in range(4)]
    u, v = [[gamma * x for x in row] for row in small['short']]
    require(
        fmpz_mat([u, v]).hnf() == fmpz_mat([row[2:] for row in ih[2:]]).hnf(),
        'exact obligation: fmpz_mat([u, v]).hnf() == fmpz_mat([row[2:] for row in ih[2:]]).hnf()',
    )
    cc = coordinates(z[2:], u, v)
    roundc = [
        (int(x.numerator) + int(x.denominator) // 2) // int(x.denominator) for x in cc
    ]
    z[2:] = [z[j + 2] - roundc[0] * u[j] - roundc[1] * v[j] for j in range(2)]
    determinant = lambda z: z[0] * z[3] - z[1] * z[2]
    if not determinant(z):
        candidate = [[z[0], z[1], z[2] + w[0], z[3] + w[1]] for w in (u, v)]
        z = min(
            (w for w in candidate if determinant(w)), key=lambda w: sum(map(abs, w))
        )
    require(
        determinant(z) and sum(map(abs, z)) <= bound,
        'exact obligation: determinant(z) and sum(map(abs, z)) <= bound',
    )
    remainder = z.copy()
    for row in ih:
        pivot = next((i for i, x in enumerate(row) if x))
        quotient, rem = divmod(remainder[pivot], row[pivot])
        require(rem == 0, 'exact obligation: rem == 0')
        remainder = [x - quotient * y for x, y in zip(remainder, row)]
    require(not any(remainder), 'exact obligation: not any(remainder)')
    prec = max(1024, 2 * bound.bit_length() + 512)
    rho = residue(3, 1, 1, h, prec)
    evaluations = [(z[j] + z[j + 1] * rho) % (1 << prec) for j in (0, 2)]
    require(
        all(evaluations) and all((vp(e, 2) >= V for e in evaluations)),
        'exact obligation: all(evaluations) and all((vp(e, 2) >= V for e in evaluations))',
    )
    rec = dict(
        h=h,
        n=n,
        r=r,
        k=k,
        V=V,
        H_bound=bound.bit_length(),
        paid_margin=V - bound.bit_length(),
        gamma=str(gamma),
        seconds=round(time.monotonic() - start, 3),
        witness=z,
        witness_H=sum(map(abs, z)).bit_length(),
        witness_value_orders=[vp(e, 2) for e in evaluations],
    )
    odd_det = small['det'] // (1 << small['V'])
    require(
        small['det2'] == small['V'] and odd_det % 2 == 1,
        "exact obligation: small['det2'] == small['V'] and odd_det % 2 == 1",
    )
    relative = small['min1_lower'] / (
        fmpq(gamma) * fmpq(2) ** (small['V'] - V) * odd_det
    )
    ratio_floor = int(relative.numerator) // int(relative.denominator)
    rec['normalized_minimum_ratio_lower_bits'] = ratio_floor.bit_length()
    for name, j in [('projection', j0), ('smaller', small)]:
        rec[name] = {key: j[key] for key in ['V', 'det2', 'det3', 'value_orders']}
        rec[name].update(
            heights=[x.bit_length() for x in j['norms']],
            det_bits=j['det'].bit_length(),
            min1_lower_bits=j['min1_lower'].bit_length(),
            coordinate_gcd_bits=[x.bit_length() for x in j['coordinate_gcds']],
            scale=str(j['scale']),
            hnf=j['hnf'],
            short=j['short'],
        )
    return rec
