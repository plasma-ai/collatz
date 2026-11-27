"""Degree-adapted saturated source updates with complete original-prefix costs.

Images here are exact images of the saturated coefficient kernel. We never
saturate their rank-two lattices to Z^2 or infer missing inverse membership.
"""

from checks import require
import argparse
import json
from pathlib import Path
from flint import fmpq_mat, fmpz_mat
from source import check, controls, conv, orbit_source, pair_record, reset_source
from contact_update import norm, vp


def raw_kernel(c, D, L):
    M = fmpz_mat([[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)])
    H, U = M.transpose().hnf(transform=True)
    check(U * M.transpose() == H and abs(int(U.det())) == 1, 'raw saturated kernel')
    K = fmpz_mat(
        [
            [int(U[i, j]) for j in range(D + 1)]
            for i in range(D + 1)
            if not any((H[i, j] for j in range(H.ncols())))
        ]
    )
    return K


def weighted_graph(K, c, D, prefix):
    o, e, d, Fpre, _ = prefix
    k = o + d
    n = D + k
    w = [2**i * 3 ** (n - i) for i in range(n + 1)]
    rows = []
    for r in range(K.nrows()):
        B = [int(K[r, j]) for j in range(D + 1)]
        A = conv(B, c, D + 1)
        C = conv(B, Fpre, n + 1)
        for j, a in enumerate(A):
            C[k + j] += 2**e * a
        rows.append(
            [B[j] * w[j] if j <= D else 0 for j in range(n + 1)]
            + [C[j] * w[j] for j in range(n + 1)]
        )
    return fmpz_mat(rows)


def reduce(K, c, D, prefix):
    G = weighted_graph(K, c, D, prefix)
    Gr, R = G.lll(transform=True)
    Ri = R.inv()
    check(
        R * G == Gr
        and abs(int(R.det())) == 1
        and all((x.denominator == 1 for x in Ri)),
        'both reduced source changes',
    )
    return (
        R * K,
        dict(forward_bits=norm(R).bit_length(), inverse_bits=norm(Ri).bit_length()),
    )


def extend_degree(K, c, D, L, prefix, pre_reduce=False):
    raw = raw_kernel(c, D, L)
    preconditioner = None
    if pre_reduce:
        raw, preconditioner = reduce(raw, c, D, prefix)
    old = fmpz_mat(
        [[int(K[i, j]) if j < D else 0 for j in range(D + 1)] for i in range(K.nrows())]
    )
    rr, rank = fmpq_mat(raw).rref()
    cols = [next((j for j in range(rr.ncols()) if rr[i, j])) for i in range(rank)]
    square = fmpq_mat([[raw[i, j] for j in cols] for i in range(rank)])
    op = fmpq_mat([[old[i, j] for j in cols] for i in range(old.nrows())])
    E = op * square.inv()
    check(
        all((x.denominator == 1 for x in E)) and E * fmpq_mat(raw) == fmpq_mat(old),
        'literal old-source inclusion',
    )
    E = fmpz_mat([[int(E[i, j]) for j in range(E.ncols())] for i in range(E.nrows())])
    H, U = E.transpose().hnf(transform=True)
    check(U * E.transpose() == H and abs(int(U.det())) == 1, 'completion HNF identity')
    for i in range(H.nrows()):
        for j in range(H.ncols()):
            check(H[i, j] == int(i == j), 'source inclusion is primitive')
    C = U.transpose().inv()
    check(
        all((x.denominator == 1 for x in C)),
        'integer extension of the old source basis',
    )
    C = fmpz_mat([[int(C[i, j]) for j in range(C.ncols())] for i in range(C.nrows())])
    basis = C * raw
    check(
        all(
            (basis[i, j] == old[i, j] for i in range(old.nrows()) for j in range(D + 1))
        ),
        'old source rows retained exactly',
    )
    G = weighted_graph(basis, c, D, prefix)
    Gold = weighted_graph(K, c, D - 1, prefix)
    n = D + prefix[0] + prefix[2]
    for i in range(old.nrows()):
        for j in range(n):
            check(
                G[i, j] == 3 * Gold[i, j] and G[i, n + 1 + j] == 3 * Gold[i, n + j],
                'same original-source coefficient price scales by exactly three under degree padding',
            )
        check(not G[i, n] and (not G[i, 2 * n + 1]), 'new padded coefficients are zero')
    new_costs = [
        sum((abs(int(G[i, j])) for j in range(G.ncols()))).bit_length()
        for i in range(old.nrows(), basis.nrows())
    ]
    reduced, rcost = reduce(basis, c, D, prefix)
    return (
        reduced,
        dict(
            added=basis.nrows() - old.nrows(),
            forward_bits=norm(C).bit_length(),
            inverse_bits=norm(U.transpose()).bit_length(),
            new_direction_cost_bits=new_costs,
            preconditioner=preconditioner,
            reduction=rcost,
        ),
    )


def add_contact(K, c, D, k, prefix):
    w = K * fmpz_mat([[c[k - j]] for j in range(D + 1)])
    if not any(w):
        return (K, dict(redundant=True, forward_bits=1, inverse_bits=1))
    H, U = w.hnf(transform=True)
    Ui = U.inv()
    check(
        U * w == H and abs(int(U.det())) == 1 and all((x.denominator == 1 for x in Ui)),
        'contact update with integral inverse',
    )
    KU = U * K
    Knew = fmpz_mat(
        [
            [int(KU[i, j]) for j in range(D + 1)]
            for i in range(KU.nrows())
            if not H[i, 0]
        ]
    )
    Knew, rcost = reduce(Knew, c, D, prefix)
    return (
        Knew,
        dict(
            forward_bits=norm(U).bit_length(),
            inverse_bits=norm(Ui).bit_length(),
            reduction=rcost,
        ),
    )


def image_check(K, c, D, L, prefix):
    o, e, d, Fpre, Y = prefix
    k = o + d
    n = D + k
    rows = []
    for i in range(K.nrows()):
        B = [int(K[i, j]) for j in range(D + 1)]
        A = conv(B, c, D + 1)
        C = conv(B, Fpre, n + 1)
        for j, a in enumerate(A):
            C[k + j] += 2**e * a
        w = [2**j * 3 ** (n - j) for j in range(n + 1)]
        rows.append(
            [
                sum((B[j] * w[j] for j in range(D + 1))),
                sum((C[j] * w[j] for j in range(n + 1))),
            ]
        )
    I = fmpz_mat(rows)
    H, U = I.hnf(transform=True)
    Ui = U.inv()
    check(
        U * I == H and abs(int(U.det())) == 1 and all((x.denominator == 1 for x in Ui)),
        'exact unsaturated image and both source transformations',
    )
    J = [
        [str(H[i, j]) for j in range(2)]
        for i in range(H.nrows())
        if any((H[i, j] for j in range(2)))
    ]
    KU = U * K
    paid = [
        pair_record([int(KU[i, j]) for j in range(D + 1)], c, D, L, d, prefix)
        for i in range(H.nrows())
        if any((H[i, j] for j in range(2)))
    ]
    return dict(
        basis=J,
        source_forward_bits=norm(U).bit_length(),
        source_inverse_bits=norm(Ui).bit_length(),
        paid_source_rows=paid,
    )


def run(kind, maxD, pre_reduce=False):
    count = 5 * maxD + 150
    if kind == 'ramp':
        c = reset_source('ramp', 4, 1, count)
        prefix = (0, 0, 1, [], None)
    else:
        c = orbit_source(31, count + 5)[5:]
        prefix = (2, 1, 5, [0, 0, 1], 28)
    D = 8
    L = 19 * D // 10 + 1
    K, initial = reduce(raw_kernel(c, D, L), c, D, prefix)
    out = []
    for newD in range(D, maxD + 1):
        transitions = []
        if newD > D:
            K, extension = extend_degree(K, c, newD, L, prefix, pre_reduce)
            transitions.append(dict(kind='degree', data=extension))
            newL = 19 * newD // 10 + 1
            for k in range(L, newL):
                K, update = add_contact(K, c, newD, k, prefix)
                transitions.append(dict(kind='contact', contact=k + 1, data=update))
            D = newD
            L = newL
        records = [
            pair_record(
                [int(K[i, j]) for j in range(D + 1)], c, D, L, prefix[2], prefix
            )
            for i in range(K.nrows())
        ]
        nz = sorted(
            (r for r in records if not r['zero_image']), key=lambda r: -r['paid_margin']
        )
        selected = []
        for rec in nz:
            if (
                not selected
                or rec['image'][0] * selected[0]['image'][1]
                != rec['image'][1] * selected[0]['image'][0]
            ):
                selected.append(rec)
            if len(selected) == 2:
                break
        chars = [r for r in nz if vp(r['image'][1]) < vp(r['image'][0])]
        J = image_check(K, c, D, L, prefix)
        row = dict(
            kind=kind,
            D=D,
            L=L,
            n=D + prefix[0] + prefix[2],
            N=L + prefix[0] + prefix[2],
            source_rank=K.nrows(),
            transitions=transitions,
            exact_image=J,
            rows=selected,
            character_row=max(chars, key=lambda r: r['paid_margin']) if chars else None,
            pair_margin=min((r['paid_margin'] for r in selected))
            if len(selected) == 2
            else None,
            character_margin=max((r['paid_margin'] for r in chars), default=None),
        )
        out.append(row)
        if D in (8, 20, 32, 48, 80):
            print(
                json.dumps(
                    {
                        k: v
                        for k, v in row.items()
                        if k
                        not in ['transitions', 'exact_image', 'rows', 'character_row']
                    }
                ),
                flush=True,
            )
    return out
