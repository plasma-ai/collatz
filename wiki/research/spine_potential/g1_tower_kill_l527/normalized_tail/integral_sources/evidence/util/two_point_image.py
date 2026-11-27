"""Actual integral image of the underdetermined two-point construction."""

from checks import require
import json
import sys
from functools import cache
from math import gcd, lcm
from pathlib import Path
from flint import fmpq, fmpz_mat, fmpq_mat
from image_minima import single, vp
from kernel import exact_det
from pade import phi, residue
from pair import raw_pair


@cache
def pairs(h, n, A, B):
    r, t = (A + B - 1, (n + B) // h)
    require(
        (n + B) % h == 0 and 1 <= r < n,
        'exact obligation: (n + B) % h == 0 and 1 <= r < n',
    )
    q = fmpq(3, 2)
    c = lambda j: q ** (-phi(j, h))
    equations = []
    for j in range(1 - B, A):
        row = [c(j - i) for i in range(n + 1)]
        den = lcm(*(int(z.denominator) for z in row))
        row = [int(den * z) for z in row]
        content = gcd(*row)
        equations.append([z // content for z in row])
    mat = fmpz_mat(equations).transpose()
    hn, u = mat.hnf(transform=True)
    require(
        hn == u * mat and abs(exact_det(u)) == 1,
        'exact obligation: hn == u * mat and abs(exact_det(u)) == 1',
    )
    vectors = [
        [int(u[i, j]) for j in range(n + 1)]
        for i in range(n + 1)
        if not any((hn[i, j] for j in range(r)))
    ]
    require(len(vectors) == n + 1 - r, 'exact obligation: len(vectors) == n + 1 - r')
    out = []
    for zz in vectors:
        Q = list(map(fmpq, zz))
        P = [-sum((Q[i] * c(j - i) for i in range(j + 1, n + 1))) for j in range(n)]
        require(
            all(
                (sum((Q[i] * c(j - i) for i in range(j + 1))) == P[j] for j in range(A))
            ),
            'exact obligation: all((sum((Q[i] * c(j - i) for i in range(j + 1))) == P[j] for j in range(A)))',
        )
        oldQ = [Q[i] * q ** (-t * i) for i in range(n + 1)]
        oldP = [sum((oldQ[i] * c(j - i) for i in range(j + 1))) for j in range(n + 1)]
        require(
            all(
                (
                    sum((oldQ[i] * c(j - i) for i in range(n + 1))) == 0
                    for j in range(n + 1, n + r + 1)
                )
            ),
            'exact obligation: all((sum((oldQ[i] * c(j - i) for i in range(n + 1))) == 0 for j in range(n + 1, n + r + 1)))',
        )
        require(
            raw_pair(P, Q, t + 2, h) == raw_pair(oldP, oldQ, 2, h),
            'exact obligation: raw_pair(P, Q, t + 2, h) == raw_pair(oldP, oldQ, 2, h)',
        )
        out.append((P, Q))
    return out


@cache
def run(h, n, A, B, kold):
    r, t = (A + B - 1, (n + B) // h)
    rows = [raw_pair(P, Q, kold + t, h) for P, Q in pairs(h, n, A, B)]
    den = lcm(*(int(v.denominator) for row in rows for v in row))
    zz = [[int(den * v) for v in row] for row in rows]
    content = gcd(*(v for row in zz for v in row))
    mat = fmpz_mat([[v // content for v in row] for row in zz])
    hn, u = mat.hnf(transform=True)
    require(
        hn == u * mat and abs(exact_det(u)) == 1,
        'exact obligation: hn == u * mat and abs(exact_det(u)) == 1',
    )
    basis = fmpz_mat(
        [
            [hn[i, j] for j in range(2)]
            for i in range(hn.nrows())
            if any((hn[i, j] for j in range(2)))
        ]
    )
    require(basis.nrows() == 2, 'exact obligation: basis.nrows() == 2')
    red, u = basis.lll(transform=True)
    require(
        red == u * basis and abs(exact_det(u)) == 1,
        'exact obligation: red == u * basis and abs(exact_det(u)) == 1',
    )
    rr = [[int(red[i, j]) for j in range(2)] for i in range(2)]
    prec = max(1024, 2 * max((abs(z).bit_length() for row in rr for z in row)) + 512)
    rho = residue(3, 1, 1, h, prec)
    vals = [(a + b * rho) % (1 << prec) for a, b in rr]
    require(all(vals), 'exact obligation: all(vals)')
    V = min((vp(z, 2) for z in vals))
    H = max((sum(map(abs, row)).bit_length() for row in rr))
    old = single(h, n, r, kold)
    change = fmpq_mat(basis) * fmpq_mat(old['hnf']).inv()
    inverse = change.inv()
    denominators = [
        lcm(*(int(v.denominator) for v in m.entries())) for m in (change, inverse)
    ]
    return dict(
        h=h,
        n=n,
        A=A,
        B=B,
        r=r,
        t=t,
        k=kold + t,
        kold=kold,
        V=V,
        H=H,
        margin=V - H,
        det2=vp(int(basis.det()), 2),
        det3=vp(int(basis.det()), 3),
        old_V=old['V'],
        old_H=max(old['norms']).bit_length(),
        old_margin=old['V'] - max(old['norms']).bit_length(),
        scale=str(fmpq(den, content)),
        old_scale=str(old['scale']),
        hnf=[[str(basis[i, j]) for j in range(2)] for i in range(2)],
        short=[[str(z) for z in row] for row in rr],
        change=[[str(change[i, j]) for j in range(2)] for i in range(2)],
        change_denominators=list(map(str, denominators)),
    )


def coupled(h, n, A, B, kold):
    j0 = run(h, n, A, B, kold)
    j1 = run(h, n, A, B, kold + 1)
    js = run(h, n - 1, A, B + 1, kold + 1)
    V = max(j0['V'], j1['V'])
    a0, a1 = (1 << V - j0['V'], 1 << V - j1['V'])
    k = j0['k']
    gamma = -a1 * fmpq(j1['scale']) * fmpq(2 ** (k + 2), 3) / fmpq(js['scale'])
    require(gamma.denominator == 1, 'exact obligation: gamma.denominator == 1')
    gamma = abs(int(gamma))
    short0 = [list(map(int, row)) for row in j0['short']]
    shorts = [list(map(int, row)) for row in js['short']]
    p = min(short0, key=lambda row: sum(map(abs, row)))
    bound = a0 * sum(map(abs, p)) + 2 * gamma * max(
        (sum(map(abs, row)) for row in shorts)
    )
    rows = []
    for P, Q in pairs(h, n, A, B):
        row = [a0 * fmpq(j0['scale']) * z for z in raw_pair(P, Q, k, h)] + [
            a1 * fmpq(j1['scale']) * z for z in raw_pair(P, Q, k + 1, h)
        ]
        require(
            all((z.denominator == 1 for z in row)),
            'exact obligation: all((z.denominator == 1 for z in row))',
        )
        rows.append(list(map(int, row)))
    mat = fmpz_mat(rows)
    hn, u = mat.hnf(transform=True)
    require(
        hn == u * mat and abs(exact_det(u)) == 1,
        'exact obligation: hn == u * mat and abs(exact_det(u)) == 1',
    )
    ih = [
        [int(hn[i, j]) for j in range(4)]
        for i in range(hn.nrows())
        if any((hn[i, j] for j in range(4)))
    ]
    require(len(ih) == 4, 'exact obligation: len(ih) == 4')
    uv = [[gamma * z for z in row] for row in shorts]
    require(
        fmpz_mat(uv).hnf() == fmpz_mat([row[2:] for row in ih[2:]]).hnf(),
        'exact obligation: fmpz_mat(uv).hnf() == fmpz_mat([row[2:] for row in ih[2:]]).hnf()',
    )

    def coords(v, u, w):
        det = u[0] * w[1] - u[1] * w[0]
        return [
            fmpq(v[0] * w[1] - v[1] * w[0], det),
            fmpq(u[0] * v[1] - u[1] * v[0], det),
        ]

    cc = coords([a0 * z for z in p], ih[0][:2], ih[1][:2])
    require(
        all((z.denominator == 1 for z in cc)),
        'exact obligation: all((z.denominator == 1 for z in cc))',
    )
    z = [int(cc[0]) * ih[0][j] + int(cc[1]) * ih[1][j] for j in range(4)]
    cc = coords(z[2:], *uv)
    rr = [
        (int(c.numerator) + int(c.denominator) // 2) // int(c.denominator) for c in cc
    ]
    z[2:] = [z[j + 2] - rr[0] * uv[0][j] - rr[1] * uv[1][j] for j in range(2)]
    determinant = lambda z: z[0] * z[3] - z[1] * z[2]
    if not determinant(z):
        candidates = [[z[0], z[1], z[2] + v[0], z[3] + v[1]] for v in uv]
        z = min(
            (c for c in candidates if determinant(c)), key=lambda c: sum(map(abs, c))
        )
    require(
        determinant(z) and sum(map(abs, z)) <= bound,
        'exact obligation: determinant(z) and sum(map(abs, z)) <= bound',
    )
    remainder = z.copy()
    for row in ih:
        pivot = next((i for i, c in enumerate(row) if c))
        coeff, rem = divmod(remainder[pivot], row[pivot])
        require(rem == 0, 'exact obligation: rem == 0')
        remainder = [a - coeff * b for a, b in zip(remainder, row)]
    require(not any(remainder), 'exact obligation: not any(remainder)')
    prec = max(1024, 2 * bound.bit_length() + 512)
    rho = residue(3, 1, 1, h, prec)
    values = [(z[j] + z[j + 1] * rho) % (1 << prec) for j in (0, 2)]
    require(
        all(values) and all((vp(c, 2) >= V for c in values)),
        'exact obligation: all(values) and all((vp(c, 2) >= V for c in values))',
    )
    return dict(
        h=h,
        n=n,
        A=A,
        B=B,
        k=k,
        kold=kold,
        V=V,
        H_bound=bound.bit_length(),
        margin=V - bound.bit_length(),
        gamma=str(gamma),
        witness=list(map(str, z)),
        witness_H=sum(map(abs, z)).bit_length(),
        value_orders=[vp(c, 2) for c in values],
        single=[j0, j1, js],
    )
