"""Exact finite tails diagnostics; entry point is ../main.py."""

from __future__ import annotations

from fractions import Fraction as F
from math import log2

from boundary import pair_record
from checks import require
from cumulative import (
    controlled,
    fmpq,
    fmpq_mat,
    fmpz_mat,
    matrix_rows,
    raw_kernel,
    setup,
    two_primary,
    weighted_graph,
)
from full_fiber import denominator, ints

XI = F(2, 3)


def lg(x):
    x = F(x)
    return log2(abs(x.numerator)) - log2(x.denominator) if x else None


def critical_p(j):
    return j * (j + 13) // 2


def critical_G(j):
    return (3 ** critical_p(j)).bit_length() - 1 - critical_p(j) - 2 * j


def get_source(kind, count=4200):
    if kind == 'critical':
        c = [0] * count
        j = 0
        while critical_p(j) < count:
            c[critical_p(j)] = 2 ** critical_G(j + 1) - 2 ** critical_G(j)
            j += 1
        pre = (0, 0, 6, [0], None)
        return (c, pre, 1)
    if kind == 'control':
        return controlled(count)
    return setup(kind, count)


def tail_function(kind, c):
    """Return certified upper tails plus a finite full-value lower bound."""
    supports = [(k, a) for k, a in enumerate(c) if a]
    J = len(supports)
    if kind == 'critical':
        rem = F(2187, 320) * F(3, 8) ** J
    elif kind == 'thue':
        rem = 2**J * XI ** (J * (J + 3) // 2) / (1 - 2 * XI ** (J + 2))
    elif kind == 'control':
        rem = 85 * 6**J * XI ** (J * (J + 3) // 2) / (1 - 6 * XI ** (J + 2))
    else:
        return None
    require(rem > 0, 'tails: rem > 0')
    weighted = [(k, a * XI**k) for k, a in supports]

    def tail(n):
        require(n < len(c), 'tails: n < len(c)')
        return sum((a for k, a in weighted if k >= n), F(0)) + rem

    return (tail, sum((a for _, a in weighted), F(0)), rem)


def first_rows(kind, D, J=0):
    L = 2 * D - J
    c, pre, sign = get_source(kind)
    K = raw_kernel(c, D, L)
    G = weighted_graph(K, c, D, pre)
    GG, U = G.lll(transform=True)
    require(
        U * G == GG and abs(int(U.det())) == 1,
        'tails: U * G == GG and abs(int(U.det())) == 1',
    )
    K, G = (U * K, GG)
    half = G.ncols() // 2
    I = fmpz_mat(
        [
            [
                sum(int(G[i, j]) for j in range(half)),
                sum(int(G[i, j]) for j in range(half, 2 * half)),
            ]
            for i in range(G.nrows())
        ]
    )
    IH, U = I.hnf(transform=True)
    require(
        U * I == IH and abs(int(U.det())) == 1,
        'tails: U * I == IH and abs(int(U.det())) == 1',
    )
    nz = [i for i in range(IH.nrows()) if any(IH[i, j] for j in range(2))]
    if len(nz) != 2:
        from boundary import summarize

        return dict(
            kind=kind,
            D=D,
            L=L,
            source_rank=K.nrows(),
            **summarize(K, c, D, L, pre, sign, kind),
        )
    zeros = [i for i in range(IH.nrows()) if i not in nz]
    T = fmpz_mat([matrix_rows(U)[i] for i in nz + zeros])
    KK, GG = (T * K, T * G)
    IE = fmpz_mat([matrix_rows(IH)[i] for i in nz])
    H, R, bits = two_primary(IE)
    S = (
        fmpq_mat(I.transpose()) * fmpq_mat(G * G.transpose()).inv() * fmpq_mat(I)
    ).inv()
    gram = fmpq_mat(H) * S * fmpq_mat(H.transpose())
    V = fmpz_mat([[1, 0], [0, 1]])
    while True:
        if gram[0, 0] > gram[1, 1]:
            W = fmpz_mat([[0, 1], [1, 0]])
            gram = W * gram * W.transpose()
            V = W * V
        q = int((gram[0, 1] / gram[0, 0] + fmpq(1, 2)).floor())
        if not q:
            break
        W = fmpz_mat([[1, 0], [-q, 1]])
        gram = W * gram * W.transpose()
        V = W * V
    require(
        gram[0, 0] <= gram[1, 1] and 2 * abs(gram[0, 1]) <= gram[0, 0],
        'tails: gram[0, 0] <= gram[1, 1] and 2 * abs(gram[0, 1]) <= gram[0, 0]',
    )
    HB = V * H
    G0 = V * R * fmpq_mat([matrix_rows(GG)[i] for i in range(2)])
    B0 = V * R * fmpq_mat([matrix_rows(KK)[i] for i in range(2)])
    if zeros:
        GK = fmpz_mat([matrix_rows(GG)[i] for i in range(2, GG.nrows())])
        BK = fmpz_mat([matrix_rows(KK)[i] for i in range(2, KK.nrows())])
        NK, W = GK.lll(transform=True)
        require(
            W * GK == NK and abs(int(W.det())) == 1,
            'tails: W * GK == NK and abs(int(W.det())) == 1',
        )
        GK, BK = (NK, W * BK)
        GN = fmpq_mat(GK)
        proj = -(G0 * GN.transpose()) * (GN * GN.transpose()).inv()
        Gstar = G0 + proj * GN
        require(
            not any(Gstar * GN.transpose()), 'tails: not any(Gstar * GN.transpose())'
        )
        q = 2 * sum(abs(int(x)) for x in GK) + 1
        rnd = fmpq_mat(
            [
                [fmpq(int((proj[i, j] * q).floor()), q) for j in range(proj.ncols())]
                for i in range(2)
            ]
        )
        B = B0 + rnd * fmpq_mat(BK)
        Ga = G0 + rnd * GN
    else:
        B, Ga, Gstar = (B0, G0, G0)
    require(
        Gstar * Gstar.transpose() == gram, 'tails: Gstar * Gstar.transpose() == gram'
    )
    require(
        all(
            sum(abs(Ga[i, j] - Gstar[i, j]) for j in range(Ga.ncols())) < 1
            for i in range(2)
        ),
        'tails: all((sum((abs(Ga[i, j] - Gstar[i, j]) for j in range(Ga.ncols()))) < 1 for i in range(2)))',
    )
    den = denominator(B)
    require(den % 2 == 1, 'tails: den % 2 == 1')
    Bout = ints(B, den)
    require(
        weighted_graph(Bout, c, D, pre) == ints(Ga, den),
        'tails: weighted_graph(Bout, c, D, pre) == ints(Ga, den)',
    )
    rows = []
    tail_data = tail_function(kind, c)
    o, e, d, fp, Y = pre
    for i, b in enumerate(matrix_rows(Bout)):
        rec = pair_record(b, c, D, L, d, pre)
        require(not rec['zero_image'], "tails: not rec['zero_image']")
        g = int(rec['gcd'])
        up, vp = rec['image']
        require(
            [g * up, g * vp] == [den * int(HB[i, j]) for j in range(2)],
            'tails: [g * up, g * vp] == [den * int(HB[i, j]) for j in range(2)]',
        )
        root = F(-vp, up) if up else None
        rec.update(
            root=str(root),
            positive_integer_root=bool(root and root > 0 and (root.denominator == 1)),
            nonnegative_image=up * vp >= 0,
            gauss_row=i,
            legal_odd_denominator=str(den),
        )
        if tail_data:
            tail, phi_lower, remainder = tail_data
            bn = sum((abs(x) * XI**j for j, x in enumerate(b)), F(0))
            shift = F(2 ** (o + e + d) * 3**D, g)
            crude = shift * bn * tail(L - D)
            sharp = shift * sum(
                (abs(x) * XI**j * tail(L - j) for j, x in enumerate(b) if x), F(0)
            )
            full_lower = (
                sum((x * XI**j for j, x in enumerate(fp)), F(0))
                + 2**e * XI ** (o + d) * phi_lower
            )
            rec.update(
                root_tail_log=lg(crude),
                shifted_root_tail_log=lg(sharp),
                coarse_nonroot=crude < 1,
                shifted_nonroot=sharp < 1,
                slope_nonroot=sharp < abs(up) * (1 + full_lower),
                slope_budget_log=lg(sharp / (abs(up) * (1 + full_lower)))
                if up
                else None,
                tail_lower=str(phi_lower),
                tail_remainder=str(remainder),
            )
            if rec['slope_nonroot']:
                require(
                    not rec['positive_integer_root'],
                    "tails: not rec['positive_integer_root']",
                )
            if Y and rec['original_value'] == '0':
                require(
                    not rec['slope_nonroot'] and (not rec['shifted_nonroot']),
                    "tails: not rec['slope_nonroot'] and (not rec['shifted_nonroot'])",
                )
        else:
            rec['tail_test'] = 'inapplicable: series not certified convergent at 2/3'
        rows.append(rec)
    V0 = L + o + e + d
    return dict(
        kind=kind,
        D=D,
        L=L,
        J=J,
        source_rank=K.nrows(),
        image_rank=2,
        two_index=bits,
        V0=V0,
        common_first_margin=V0 - lg(F(str(G.ncols() * gram[0, 0]))) / 2,
        common_second_margin=V0 - lg(F(str(G.ncols() * gram[1, 1]))) / 2,
        gram=[[str(gram[i, j]) for j in range(2)] for i in range(2)],
        selected=rows,
    )


def display(rec):
    keep = (
        'image',
        'V',
        'paid_margin',
        'root',
        'positive_integer_root',
        'nonnegative_image',
        'root_tail_log',
        'shifted_root_tail_log',
        'coarse_nonroot',
        'shifted_nonroot',
        'slope_nonroot',
        'slope_budget_log',
        'tail_test',
        'original_value',
    )
    out = {k: v for k, v in rec.items() if k not in ('selected', 'gram')}
    out['selected'] = [
        {k: v for k, v in r.items() if k in keep} for r in rec['selected']
    ]
    return out
