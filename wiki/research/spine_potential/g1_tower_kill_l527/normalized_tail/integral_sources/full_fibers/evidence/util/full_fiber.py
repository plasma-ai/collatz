"""Full fiber: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from math import gcd, lcm, log2, floor
from flint import fmpz_mat, fmpq_mat, fmpq
from boundary import (
    setup,
    raw_kernel,
    weighted_graph,
    pair_record,
    rowlist,
    v2,
    summarize,
)


def ints(M, den=1):
    require(
        all(((x * den).denominator == 1 for x in M)), 'full_fiber: exact obligation 17'
    )
    return fmpz_mat(
        [[int(M[i, j] * den) for j in range(M.ncols())] for i in range(M.nrows())]
    )


def denominator(M):
    return lcm(*(int(x.denominator) for x in M))


def two_primary(I):
    a = min((v2(x) for x in I if x))
    II = [[int(I[i, j]) // 2**a for j in range(2)] for i in range(2)]
    swap = not any((row[0] % 2 for row in II))
    if swap:
        II = [row[::-1] for row in II]
    r = next((row for row in II if row[0] % 2))
    e = v2(II[0][0] * II[1][1] - II[0][1] * II[1][0])
    slope = r[1] * pow(r[0], -1, 2**e) % 2**e if e else 0
    HH = [[2**a, 2**a * slope], [0, 2 ** (a + e)]]
    if swap:
        HH = [row[::-1] for row in HH]
    H = fmpz_mat(HH)
    R = fmpq_mat(H) * fmpq_mat(I).inv()
    require(denominator(R) % 2 == 1, 'full_fiber: exact obligation 37')
    return (H, R, 2 * a + e)


def compute(kind, D, L, source_data=None):
    c, pre, sign = setup(kind, 10 * L + 200) if source_data is None else source_data
    require(sign == 1, 'full_fiber: exact obligation 43')
    K = raw_kernel(c, D, L)
    G = weighted_graph(K, c, D, pre)
    Gr, V = G.lll(transform=True)
    require(V * G == Gr and abs(int(V.det())) == 1, 'full_fiber: exact obligation 47')
    K, G = (V * K, Gr)
    n = G.ncols() // 2
    I = fmpz_mat(
        [
            [
                sum((int(G[i, j]) for j in range(n))),
                sum((int(G[i, j]) for j in range(n, 2 * n))),
            ]
            for i in range(G.nrows())
        ]
    )
    IH, U = I.hnf(transform=True)
    require(U * I == IH and abs(int(U.det())) == 1, 'full_fiber: exact obligation 52')
    image_rows = [i for i in range(IH.nrows()) if any((IH[i, j] for j in range(2)))]
    if len(image_rows) != 2:
        res = summarize(K, c, D, L, pre, sign, kind)
        return dict(kind=kind, D=D, L=L, source_rank=K.nrows(), **res)
    null_rows = [i for i in range(IH.nrows()) if i not in image_rows]
    idx = image_rows + null_rows
    TT = fmpz_mat([[int(U[i, j]) for j in range(U.ncols())] for i in idx])
    KK, GG = (TT * K, TT * G)
    IE = fmpz_mat([[int(IH[i, j]) for j in range(2)] for i in image_rows])
    H, R, index_bits = two_primary(IE)
    GK = fmpz_mat(
        [[int(GG[i, j]) for j in range(GG.ncols())] for i in range(2, GG.nrows())]
    )
    BK = fmpz_mat(
        [[int(KK[i, j]) for j in range(KK.ncols())] for i in range(2, KK.nrows())]
    )
    GE = fmpq_mat([[int(GG[i, j]) for j in range(GG.ncols())] for i in range(2)])
    BE = fmpq_mat([[int(KK[i, j]) for j in range(KK.ncols())] for i in range(2)])
    G0, B0 = (R * GE, R * BE)
    if GK.nrows():
        NG, NV = GK.lll(transform=True)
        require(
            NV * GK == NG and abs(int(NV.det())) == 1, 'full_fiber: exact obligation 70'
        )
        BK = NV * BK
        GK = NG
        N = fmpq_mat(GK)
        projection = -(G0 * N.transpose()) * (N * N.transpose()).inv()
        Gstar = G0 + projection * N
        require(not any(Gstar * N.transpose()), 'full_fiber: exact obligation 76')
    else:
        projection = fmpq_mat(2, 0)
        Gstar = G0
    denstar = denominator(Gstar)
    red, VV = ints(Gstar, denstar).lll(transform=True)
    require(
        VV * ints(Gstar, denstar) == red and abs(int(VV.det())) == 1,
        'full_fiber: exact obligation 82',
    )
    H = VV * H
    G0 = VV * G0
    B0 = VV * B0
    projection = VV * projection
    Gstar = VV * Gstar
    kernel_mass = sum((abs(int(x)) for x in GK))
    q = 2 * kernel_mass + 1 if kernel_mass else 1
    require(q % 2, 'full_fiber: exact obligation 88')
    rounded = fmpq_mat(
        [
            [
                fmpq(int((projection[i, j] * q).floor()), q)
                for j in range(projection.ncols())
            ]
            for i in range(2)
        ]
    )
    B = B0 + rounded * fmpq_mat(BK) if GK.nrows() else B0
    GGactual = G0 + rounded * fmpq_mat(GK) if GK.nrows() else G0
    for i in range(2):
        require(
            sum((abs(GGactual[i, j] - Gstar[i, j]) for j in range(Gstar.ncols()))) < 1,
            'full_fiber: exact obligation 94',
        )
    den = denominator(B)
    require(den % 2, 'full_fiber: exact obligation 96')
    Bout = ints(B, den)
    require(
        weighted_graph(Bout, c, D, pre) == ints(GGactual, den),
        'full_fiber: exact obligation 98',
    )
    recs = [pair_record(row, c, D, L, pre[2], pre) for row in rowlist(Bout)]
    for i, rec in enumerate(recs):
        require(not rec['zero_image'], 'full_fiber: exact obligation 101')
        require(
            [int(rec['gcd']) * x for x in rec['image']]
            == [den * int(H[i, j]) for j in range(2)],
            'full_fiber: exact obligation 102',
        )
        expected = sum((abs(GGactual[i, j]) for j in range(GGactual.ncols())))
        require(
            int(rec['raw_cost']) == den * expected, 'full_fiber: exact obligation 104'
        )
        if pre[-1] is not None and int(rec['original_value']):
            exp = rec['V']
            lhs = 2 ** max(0, exp) * int(rec['gcd'])
            rhs = 2 ** max(0, -exp) * pre[-1] * int(rec['raw_cost'])
            require(lhs <= rhs, 'full_fiber: exact obligation 107')
    require(
        recs[0]['image'][0] * recs[1]['image'][1]
        != recs[1]['image'][0] * recs[0]['image'][1],
        'full_fiber: exact obligation 108',
    )
    margin = min((r['paid_margin'] for r in recs))
    bit = floor(margin)
    for rec in recs:
        exp = rec['V'] - bit
        require(
            2 ** max(0, exp) * int(rec['gcd'])
            > 2 ** max(0, -exp) * int(rec['raw_cost']),
            'full_fiber: exact obligation 113',
        )
    return dict(
        kind=kind,
        D=D,
        L=L,
        source_rank=K.nrows(),
        image_rank=2,
        kernel_rank=GK.nrows(),
        two_index=index_bits,
        real_denominator_bits=denstar.bit_length(),
        real_denominator_v2=v2(denstar),
        paid_odd_denominator_bits=den.bit_length(),
        pair_margin=margin,
        certified_bits=bit,
        selected=recs,
    )
