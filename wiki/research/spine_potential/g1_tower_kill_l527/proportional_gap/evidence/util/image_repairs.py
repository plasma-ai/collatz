"""Bounded tests of sparse centered, cofactor and paid near-node repairs."""

from __future__ import annotations

import math
import time

from flint import fmpq, fmpq_mat, fmpz_mat

from .centered import extension
from .centered_packets import G, S, least
from .core import vp
from .exact import require
from .field_descent import ONE, ZERO, approximation, monomial, mul, power, project
from .weighted_source import PI, E, field_data


def summary(co, K):
    ct = math.gcd(*co)
    if not ct:
        return {'zero': True}
    pp = [c // ct for c in co]
    height = sum(map(abs, pp)).bit_length()
    return dict(
        H=height,
        lower=K - vp(ct, 2),
        margin=K - vp(ct, 2) - height,
        content_v2=vp(ct, 2),
        escape3=all(
            sum(c * pow(r, j, 3) for j, c in enumerate(pp)) % 3 for r in range(3)
        ),
    )


def packets(n):
    start = time.monotonic()
    shifts = sorted({c + 10 * s for c in (0, -n, -2 * n, -3 * n) for s in range(n + 1)})
    A, B = extension(min(shifts), max(shifts) + 11 * n, 3, 1)
    gg = []
    for z in shifts:
        am = fmpq_mat([[A[z + i + 10 * j] for j in range(n)] for i in range(n)])
        bm = fmpq_mat([[B[z + i + 10 * j] for j in range(n)] for i in range(n)])
        f = (-am.solve(bm)).charpoly()
        den = math.lcm(*(int(c.q) for c in f))
        co = [int(c * den) for c in f]
        ct = math.gcd(*co)
        co = [c // ct for c in co]
        det = am.det()
        d2 = vp(det.p, 2) - vp(det.q, 2)
        require(
            d2 == 10 * n - sum(S(z + 11 * i) + G(z + 11 * i) for i in range(n)),
            'leading determinant',
        )
        trop, ways, _ = least(n, z)
        gg.append((z, co, trop - d2 + vp(co[-1], 2)))
    K = max(x[2] for x in gg)
    rows = [[c << (K - L) for c in co] for z, co, L in gg]
    simple = []
    for i, row in enumerate(rows):
        rec = summary(row, K)
        rec.update(terms=[(i, 1)])
        simple.append(rec)
        for j in range(i):
            for sign in (-2, -1, 1, 2):
                co = [x + sign * y for x, y in zip(row, rows[j])]
                rec = summary(co, K)
                rec.update(terms=[(i, 1), (j, sign)])
                simple.append(rec)
    valid = [x for x in simple if not x.get('zero')]
    best = max(valid, key=lambda x: x['margin'])
    escaping = [x for x in valid if x['escape3']]
    rec = dict(
        test='X1',
        n=n,
        K=K,
        shifts=shifts,
        best_sparse=best,
        best_sparse_escaping=max(escaping, key=lambda x: x['margin'])
        if escaping
        else None,
        seconds=time.monotonic() - start,
    )
    return rec


def cofactor(h, a=3, eta=1):
    rec = approximation(h, 4 * h + 4, a, eta)
    return rec


def near_node(h, k, reduce=False):
    m = 4 * h + 4
    r = monomial(26, 3)
    z0 = monomial(295, 3**11)
    z1 = z0 * fmpq(3, 2)
    H = [ONE]
    from .field_descent import inv

    for z in (z0, z1):
        for j in range(m + 1, m + h + 1):
            node = mul(power(r, -j), inv(z))
            nxt = [ZERO] * (len(H) + 1)
            for i, c in enumerate(H):
                nxt[i] -= mul(node, c)
                nxt[i + 1] += c
            H = nxt
    alpha = fmpq(2**k - 1, 2**k)
    fd = field_data(h, 2, m, 3, 1)
    atroot = []
    for j in range(3):
        atroot.append(
            sum(
                (
                    mul(c, power(r, -(i + j) * (i + j + 1) // 2)) * alpha ** (i + j)
                    for i, c in enumerate(H)
                ),
                ZERO,
            )
        )
    cols = []
    for j, (A, C) in enumerate(fd):
        for e in range(20):
            Ae = mul(monomial(e), A)
            ar = mul(monomial(e), atroot[j])
            cols.append(
                [project(mul(monomial(f), Ae)) - PI[f] * project(Ae) for f in E[1:]]
                + [ar[f] for f in range(20)]
            )
    eq = []
    bits = []
    for j in range(25):
        row = [c[j] for c in cols]
        den = math.lcm(*(int(v.q) for v in row))
        ir = [int(v * den) for v in row]
        ct = math.gcd(*ir)
        ir = [v // ct for v in ir]
        eq.append(ir)
        bits.append(sum(map(abs, ir)).bit_length())
    matrix = fmpz_mat(eq)
    rec = dict(
        test='X3',
        h=h,
        k=k,
        rank=matrix.rank(),
        coordinate_dimension=60,
        max_root_row_bits=max(bits[5:]),
        max_descent_row_bits=max(bits[:5]),
        root_order=1,
        nominal_log_gain=k,
    )
    if reduce:
        AH, AT = matrix.transpose().hnf(transform=True)
        keep = [i for i in range(60) if not any(AH[i, j] for j in range(25))]
        S = fmpz_mat([[AT[i, j] for j in range(60)] for i in keep]).lll()
        require(
            S.nrows() == 35 and S * matrix.transpose() == fmpz_mat(35, 25),
            'root plus descent kernel',
        )
        outs = [
            (project(mul(monomial(e), A)), -project(mul(monomial(e), C)))
            for A, C in fd
            for e in range(20)
        ]
        D = math.lcm(*(int(x.q) for rr in outs for x in rr))
        Out = fmpz_mat([[int(x * D) for x in rr] for rr in outs])
        k0 = m + h + 1
        L = 2 * h + 2
        tail20 = 26 * (k0 * (k0 - 1) // 2 - k0 * L) + 275 * (k0 - L) - 200
        K = vp(D, 2) - (-(tail20 - 3) // 20)
        p = 13 * h * h + 80 * h
        images = S * Out
        lattice = fmpz_mat(
            [
                [int(S[i, j]) << p for j in range(60)] + [int(images[i, 0])]
                for i in range(35)
            ]
        )
        red, U = lattice.lll(transform=True)
        require(
            U * lattice == red and abs(int(U.det())) == 1,
            'weighted root lattice reduction',
        )
        vals = U * images
        rows = []
        for i in range(35):
            co = [int(vals[i, 1]), int(vals[i, 0])]
            rr = summary(co, K)
            if not rr.get('zero'):
                rows.append(rr)
        rec.update(
            K=K,
            zero_rows=35 - len(rows),
            best=max(rows, key=lambda rr: rr['margin']) if rows else None,
            best_escaping=max(
                (rr for rr in rows if rr['escape3']),
                key=lambda rr: rr['margin'],
                default=None,
            ),
        )
    return rec


def run(checker, quick=False):
    for n, ordinary, escaping in ((2, -21, -24), (4, -149, -166)):
        rec = packets(n)
        require(
            rec['best_sparse']['margin'] == ordinary, 'specified sparse centered class'
        )
        require(
            rec['best_sparse_escaping']['margin'] == escaping,
            'sparse centered residue escape',
        )
        checker.check(f'n={n}: bounded sparse centered combinations', True)
    for h, expected in ((1, -1101), (2, -2595), (4, -6834), (6, -12757)):
        if quick and h > 2:
            continue
        rec = cofactor(h)
        require(rec['margin'] == expected, 'complete norm-cofactor margin')
        checker.check(f'h={h}: complete norm-cofactor construction', True)
    require(cofactor(2, 3, -1)['margin'] == -2595, 'cofactor offset control')
    require(cofactor(2, 5, 1)['margin'] == -3956, 'cofactor multiplier control')
    for h, k, expected in (
        (2, 2, -101),
        (4, 4, -194),
        (4, 16, -205),
        (6, 6, -307),
        (6, 36, -321),
    ):
        if quick and h > 2:
            continue
        rec = near_node(h, k, True)
        require(rec['rank'] == 25, 'twenty additional paid field conditions')
        require(rec['best_escaping']['margin'] == expected, 'paid near-node first test')
        checker.check(f'h={h},k={k}: full near-node kernel and primitive margin', True)
