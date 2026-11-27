"""Third fiber: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from math import gcd, lcm, log2, floor
from flint import fmpz_mat, fmpq_mat, fmpq
from full_fiber import two_primary, ints, denominator
from boundary import setup, conv, v2


def fiber(K, G, I):
    red, U = G.lll(transform=True)
    require(U * G == red and abs(int(U.det())) == 1, 'third_fiber: exact obligation 14')
    K, G, I = (U * K, red, U * I)
    HI, T = I.hnf(transform=True)
    require(T * I == HI and abs(int(T.det())) == 1, 'third_fiber: exact obligation 17')
    ix = [i for i in range(HI.nrows()) if any((HI[i, j] for j in range(2)))]
    if len(ix) != 2:
        return (None, len(ix), K, G, I)
    ni = [i for i in range(HI.nrows()) if i not in ix]
    TT = fmpz_mat([[int(T[i, j]) for j in range(T.ncols())] for i in ix + ni])
    K, G = (TT * K, TT * G)
    IE = fmpz_mat([[int(HI[i, j]) for j in range(2)] for i in ix])
    H, R, bits = two_primary(IE)
    G0 = R * fmpq_mat([[int(G[i, j]) for j in range(G.ncols())] for i in range(2)])
    K0 = R * fmpq_mat([[int(K[i, j]) for j in range(K.ncols())] for i in range(2)])
    GN = fmpz_mat(
        [[int(G[i, j]) for j in range(G.ncols())] for i in range(2, G.nrows())]
    )
    KN = fmpz_mat(
        [[int(K[i, j]) for j in range(K.ncols())] for i in range(2, K.nrows())]
    )
    if GN.nrows():
        red, U = GN.lll(transform=True)
        require(
            U * GN == red and abs(int(U.det())) == 1, 'third_fiber: exact obligation 31'
        )
        GN, KN = (red, U * KN)
        Q = fmpq_mat(GN)
        pp = -(G0 * Q.transpose()) * (Q * Q.transpose()).inv()
        GS = G0 + pp * Q
        require(not any(GS * Q.transpose()), 'third_fiber: exact obligation 36')
    else:
        GS = G0
        pp = fmpq_mat(2, 0)
    ds = denominator(GS)
    red, U = ints(GS, ds).lll(transform=True)
    require(
        U * ints(GS, ds) == red and abs(int(U.det())) == 1,
        'third_fiber: exact obligation 40',
    )
    H, G0, K0, GS, pp = (U * H, U * G0, U * K0, U * GS, U * pp)
    q = 2 * sum((abs(int(x)) for x in GN)) + 1
    require(q % 2, 'third_fiber: exact obligation 43')
    rr = fmpq_mat(
        [
            [fmpq(int((pp[i, j] * q).floor()), q) for j in range(pp.ncols())]
            for i in range(2)
        ]
    )
    KA = K0 + rr * fmpq_mat(KN) if GN.nrows() else K0
    GA = G0 + rr * fmpq_mat(GN) if GN.nrows() else G0
    for i in range(2):
        require(
            sum((abs(GA[i, j] - GS[i, j]) for j in range(GS.ncols()))) < 1,
            'third_fiber: exact obligation 47',
        )
    den = denominator(KA)
    require(den % 2, 'third_fiber: exact obligation 48')
    return (
        dict(
            source_rank=K.nrows(),
            kernel_rank=GN.nrows(),
            two_index=bits,
            real_denominator_bits=ds.bit_length(),
            real_denominator_v2=v2(ds),
            paid_odd_denominator_bits=den.bit_length(),
        ),
        2,
        ints(KA, den),
        ints(GA, den),
        den * H,
    )


def case(kind, D):
    N = 14 * D // 5
    count = 4 * N + 100
    c, pre, sign = setup(kind, count)
    require(pre[:2] == (0, 0), 'third_fiber: exact obligation 57')
    mult = 5 if kind == 'five_cycle' else 3
    R = [
        (1 - (-1) ** k) * c[k] + ((1 + (-1) ** (k - 1)) * c[k - 1] if k else 0)
        for k in range(count)
    ]
    w = conv([-2, mult], R, count)
    rows = [
        [c[k - j] for j in range(D + 1)] + [w[k - j] for j in range(D + 1)]
        for k in range(D + 1, N)
    ]
    M = fmpz_mat(rows).transpose()
    HH, U = M.hnf(transform=True)
    require(U * M == HH and abs(int(U.det())) == 1, 'third_fiber: exact obligation 64')
    ix = [i for i in range(2 * D + 2) if not any((HH[i, j] for j in range(HH.ncols())))]
    K = fmpz_mat([[int(U[i, j]) for j in range(2 * D + 2)] for i in ix])
    weights = [2**j * mult ** (D - j) for j in range(D + 1)]

    def graph(row):
        B = row[: D + 1]
        C = row[D + 1 :]
        A = [x + y for x, y in zip(conv(B, c, D + 1), conv(C, w, D + 1))]
        G = (
            [mult ** pre[2] * b * t for b, t in zip(B, weights)]
            + [2 ** pre[2] * a * t for a, t in zip(A, weights)]
            + [32 * z * t for z, t in zip(C, weights)]
        )
        return (G, A, B, C)

    GI = [graph([int(K[i, j]) for j in range(K.ncols())])[0] for i in range(K.nrows())]
    G = fmpz_mat(GI)
    I = fmpz_mat([[sum(g[: D + 1]), sum(g[D + 1 : 2 * D + 2])] for g in GI])
    meta, rank, KK, GG, II = fiber(K, G, I)
    recs = []
    roots = zero = 0
    mod = 2 ** (N + pre[2] + 20)
    phi = sum((a * pow(2, j, mod) * pow(mult, -j, mod) for j, a in enumerate(c))) % mod
    yy = -sign * pow(2, pre[2], mod) * pow(mult, -pre[2], mod) * phi % mod
    for i in range(KK.nrows()):
        row = [int(KK[i, j]) for j in range(KK.ncols())]
        gg, A, B, C = graph(row)
        require(
            gg == [int(GG[i, j]) for j in range(GG.ncols())],
            'third_fiber: exact obligation 84',
        )
        full = [a + b for a, b in zip(conv(B, c, N), conv(C, w, N))]
        require(
            full[: D + 1] == A and (not any(full[D + 1 :])),
            'third_fiber: exact obligation 86',
        )
        u, v = (int(II[i, 0]), int(II[i, 1]))
        require(
            [u, v] == [sum(gg[: D + 1]), sum(gg[D + 1 : 2 * D + 2])],
            'third_fiber: exact obligation 88',
        )
        g = gcd(u, v)
        if not g:
            zero += 1
            continue
        cost = sum((abs(x) for x in gg))
        V = N + pre[2] - v2(g)
        require(
            (u * yy + sign * v) % 2 ** (N + pre[2]) == 0,
            'third_fiber: exact obligation 92',
        )
        value = (u * pre[-1] + sign * v) // g if pre[-1] is not None else None
        if value is not None:
            if not value:
                roots += 1
            else:
                require(v2(value) >= V, 'third_fiber: exact obligation 97')
                require(
                    2 ** max(0, V) * g <= 2 ** max(0, -V) * max(1, pre[-1]) * cost,
                    'third_fiber: exact obligation 98',
                )
        recs.append(
            dict(
                A=A,
                B=B,
                C=C,
                image=[u // g, v // g],
                gcd=str(g),
                V=V,
                raw_cost=str(cost),
                paid_margin=V - log2(cost) + log2(g),
                original_value=value,
            )
        )
    pair = None
    if rank == 2:
        require(len(recs) == 2, 'third_fiber: exact obligation 103')
        require(
            recs[0]['image'][0] * recs[1]['image'][1]
            != recs[1]['image'][0] * recs[0]['image'][1],
            'third_fiber: exact obligation 104',
        )
        pair = min((x['paid_margin'] for x in recs))
        bit = floor(pair)
        for r in recs:
            ex = r['V'] - bit
            require(
                2 ** max(0, ex) * int(r['gcd']) > 2 ** max(0, -ex) * int(r['raw_cost']),
                'third_fiber: exact obligation 108',
            )
    return dict(
        kind=kind,
        D=D,
        N=N,
        image_rank=rank,
        source_rank=K.nrows(),
        zero_rows=zero,
        root_rows=roots,
        pair_margin=pair,
        meta=meta,
        selected=recs,
    )
