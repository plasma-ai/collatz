"""Exact arithmetic of the adjacent evaluated partial-Pade image."""

from checks import require
from itertools import combinations
from math import gcd, lcm
from flint import fmpq, fmpz, fmpz_mat
from pade import phi, residue
from pair import raw_pair
from kernel import make_kernel, exact_det


def valuation(x, p):
    if x == 0:
        return None
    x = abs(int(x))
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def structure(h, n, r, k):
    q = fmpq(3, 2)
    kernel = make_kernel(h, n, r)
    raw = []
    for zs in kernel:
        Q = list(map(fmpq, zs))
        P = [
            sum((Q[i] * q ** (-phi(j - i, h)) for i in range(j + 1)))
            for j in range(n + 1)
        ]
        raw.append(raw_pair(P, Q, k, h) + raw_pair(P, Q, k + 1, h))
    scaled = [[0] * 4 for _ in raw]
    V = []
    normalization = []
    for start in (0, 2):
        den = lcm(*(int(row[j].denominator) for row in raw for j in (start, start + 1)))
        vals = [[int(row[j] * den) for j in (start, start + 1)] for row in raw]
        content = gcd(*(v for row in vals for v in row))
        normalization.append(
            dict(
                den=int(den),
                content=int(content),
                den_v2=valuation(den, 2),
                den_v3=valuation(den, 3),
                content_v2=valuation(content, 2),
                content_v3=valuation(content, 3),
            )
        )
        vals = [[v // content for v in row] for row in vals]
        for target, row in zip(scaled, vals, strict=True):
            target[start : start + 2] = row
        precision = max(
            2048, 2 * max((abs(v).bit_length() for row in vals for v in row)) + 512
        )
        bank = residue(3, 1, 1, h, precision)
        evaluations = [(a + b * bank) % (1 << precision) for a, b in vals]
        require(any(evaluations), 'image:48: any(evaluations)')
        V.append(min(((e & -e).bit_length() - 1 for e in evaluations if e)))
    common = max(V)
    for row in scaled:
        for i in range(4):
            row[i] *= 1 << common - V[i // 2]
    mat = fmpz_mat(scaled)
    hn, trans = mat.hnf(transform=True)
    require(
        hn == trans * mat and abs(exact_det(trans)) == 1,
        'image:56: hn == trans * mat and abs(exact_det(trans)) == 1',
    )
    rows = [
        [int(hn[i, j]) for j in range(4)]
        for i in range(hn.nrows())
        if any((hn[i, j] for j in range(4)))
    ]
    require(len(rows) == 4, 'image:58: len(rows) == 4')
    basis = fmpz_mat(rows)
    minors = [1]
    for size in range(1, 5):
        minors.append(
            gcd(
                *(
                    abs(int(fmpz_mat([[rows[i][j] for j in cols] for i in inds]).det()))
                    for inds in combinations(range(4), size)
                    for cols in combinations(range(4), size)
                )
            )
        )
    smith = [minors[i + 1] // minors[i] for i in range(4)]
    smith_factors = [[[int(p), int(e)] for p, e in fmpz(v).factor()] for v in smith]
    red, u = basis.lll(transform=True)
    require(
        red == u * basis and abs(exact_det(u)) == 1,
        'image:68: red == u * basis and abs(exact_det(u)) == 1',
    )
    reduced = [[int(red[i, j]) for j in range(4)] for i in range(4)]
    return dict(
        h=h,
        n=n,
        r=r,
        k=k,
        V=common,
        raw_V=V,
        normalization=normalization,
        hnf=rows,
        lll=reduced,
        smith=smith,
        smith_factors=smith_factors,
        heights=[sum((abs(v) for v in row)).bit_length() for row in reduced],
        determinant_bits=minors[-1].bit_length(),
    )
