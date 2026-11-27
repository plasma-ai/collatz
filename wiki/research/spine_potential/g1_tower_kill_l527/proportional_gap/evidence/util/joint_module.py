"""Full integral degree-truncated polynomial module, joint evaluation and source intersection.

Exact finite reconstruction; no asymptotic assertion or external inputs.
"""

from __future__ import annotations

import json
import math
import sys
from functools import lru_cache

sys.set_int_max_str_digits(0)
from flint import fmpq, fmpq_mat, fmpz_mat

from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    inv,
    monomial,
    mul,
    power,
    require,
    vp_int,
)
from util.covolume_dual import build, logq
from util.field_descent import project
from util.mixed_congruences import short_U
from util.rational_grid import evaluate
from util.three_grid import degree, det3, residual_ideal, subtract, times_linear


def emit(stage, **kw):
    record = dict(stage=stage)
    record.update(kw)
    print(json.dumps(record), flush=True)


def row_lattice(M, transform=False, lll_basis=False):
    den = math.lcm(*(int(x.q) for x in M.entries()))
    Z = fmpz_mat(
        [[int(M[i, j] * den) for j in range(M.ncols())] for i in range(M.nrows())]
    )
    if lll_basis:
        H, T = Z.lll(transform=True)
        require(
            T * Z == H and abs(T.det()) == 1,
            'exact unimodular lattice reduction transformation',
        )
    elif transform:
        H, T = Z.hnf(transform=True)
        require(T * Z == H and abs(T.det()) == 1, 'exact row-HNF transformation')
    else:
        H = Z.hnf()
        T = None
    n = M.ncols()
    ids = [i for i in range(H.nrows()) if any(H[i, j] for j in range(n))]
    require(len(ids) == n, 'exact full rank lattice basis')
    B = fmpq_mat([[fmpq(H[i, j], den) for j in range(n)] for i in ids])
    require(B.det() != 0, 'independent row lattice basis')
    require(
        all(x.q == 1 for x in (M * B.inv()).entries()),
        'all original generators belong to row lattice',
    )
    if transform:
        TT = fmpq_mat([[T[i, j] for j in range(M.nrows())] for i in ids])
        require(TT * M == B, 'basis has exact original-generator expressions')
        return B, TT
    return B


def integral_coefficients(C):
    """Intersect one exact rational congruence at a time, with triangular bases."""
    n = C.nrows()
    B = fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    index = 1
    changes = 0
    for col in range(C.ncols()):
        v = fmpq_mat(
            [[C[i, col] - int(C[i, col].p) // int(C[i, col].q)] for i in range(n)]
        )
        w = fmpq_mat(B) * v
        den = math.lcm(*(int(x.q) for x in w.entries()))
        if den == 1:
            continue
        nums = [int(x * den) % den for x in w.entries()]
        lifted = fmpz_mat([[den]] + [[x] for x in nums])
        H, T = lifted.hnf(transform=True)
        require(T * lifted == H, 'exact single-congruence kernel transformation')
        K = fmpz_mat([[T[i + 1, j + 1] for j in range(n)] for i in range(n)])
        step = den // math.gcd(den, *nums)
        require(abs(K.det()) == step, 'complete congruence preimage index')
        B = K * B
        require(
            all(not B[i, j] for i in range(n) for j in range(i + 1, n)),
            'triangular congruence basis preserves the coordinate filtration',
        )
        # Exact row reduction of a lower-triangular basis; no generic 100-D HNF.
        rows = [[int(B[i, j]) for j in range(n)] for i in range(n)]
        for i in range(n):
            if rows[i][i] < 0:
                rows[i] = [-x for x in rows[i]]
            for j in range(i - 1, -1, -1):
                q = rows[i][j] // rows[j][j]
                if q:
                    for k in range(j + 1):
                        rows[i][k] -= q * rows[j][k]
        B = fmpz_mat(rows)
        index *= step
        changes += 1
        if changes % 10 == 0:
            emit(
                'coefficient_congruences',
                column=col,
                changes=changes,
                index_bits=index.bit_length(),
            )
    require(
        abs(B.det()) == index,
        'full integrality index is the product of exact preimage indices',
    )
    V = fmpq_mat(B)
    require(
        all(x.q == 1 for x in (V * C).entries()),
        'all coefficient integrality conditions hold',
    )
    emit(
        'coefficient_congruences_complete',
        changes=changes,
        index_bits=index.bit_length(),
    )
    return V


def interpolation(h, a):
    r = h - h // 6
    q = monomial(26, a)
    z = monomial(295, a**11)
    beta = ONE * fmpq(a, 2)
    E = [[[ONE if i == j else ZERO] for j in range(3)] for i in range(3)]
    points = []
    prod = ONE
    for k in range(1 - r, r + 1):
        char = ONE if k % 2 == 0 else mul(monomial(3), power(q, (k - 1) // 2))
        c = mul(power(beta, 2 * k - 12), char)
        U = short_U(k, q, z, beta, c)
        x = power(q, -k)
        v = [-U, -c, ONE]
        ds = [sum((mul(evaluate(P, x), b) for P, b in zip(row, v)), ZERO) for row in E]
        losses, _, _ = residual_ideal(ds, a)
        p = min(
            (i for i in range(3) if ds[i]), key=lambda i: (degree(E[i]), losses[i], i)
        )
        for i in range(3):
            if i != p and ds[i]:
                c = mul(ds[i], inv(ds[p]))
                E[i] = [subtract(P, Q, c) for P, Q in zip(E[i], E[p])]
        E[p] = [times_linear(P, x) for P in E[p]]
        points.append((x, v))
        prod = mul(prod, beta - x)
    deg = [degree(row) for row in E]
    lead = [[P[d] if d < len(P) else ZERO for P in row] for d, row in zip(deg, E)]
    require(det3(lead) != ZERO, 'predictable-degree basis')
    require(
        det3([[evaluate(P, beta) for P in row] for row in E]) == prod,
        'full polynomial-module determinant',
    )
    for x, v in points:
        require(
            all(
                sum((mul(evaluate(P, x), b) for P, b in zip(row, v)), ZERO) == ZERO
                for row in E
            ),
            'all exact graph interpolation conditions',
        )
    return E, deg, beta, len(points)


@lru_cache(maxsize=8)
def coefficient_module(h, a, D):
    E, deg, beta, N = interpolation(h, a)
    polys = []
    for row, d in zip(E, deg):
        for shift in range(D - d + 1):
            polys.append([[ZERO] * shift + P for P in row])
    require(len(polys) == 3 * (D + 1) - N, 'full degree-truncated F-module dimension')
    # Normalize the F-row space first. Its pivot coefficients are 1, so the
    # coefficient-column lattice contains Z^n. Reducing other columns modulo
    # that copy of Z^n avoids huge irrelevant integer parts in exact HNF.
    Frows = [
        [P[k] if k < len(P) else ZERO for P in row for k in range(D + 1)]
        for row in polys
    ]
    piv = 0
    pivot_columns = []
    for col in range(3 * (D + 1)):
        candidates = [i for i in range(piv, len(Frows)) if Frows[i][col]]
        if not candidates:
            continue
        pivot_columns.append(col)
        j = candidates[0]
        Frows[piv], Frows[j] = Frows[j], Frows[piv]
        c = inv(Frows[piv][col])
        Frows[piv] = [mul(c, x) for x in Frows[piv]]
        for i in range(len(Frows)):
            if i != piv and Frows[i][col]:
                c = Frows[i][col]
                Frows[i] = [x - mul(c, y) for x, y in zip(Frows[i], Frows[piv])]
        piv += 1
        if piv == len(Frows):
            break
    require(piv == len(Frows), 'normalized full coefficient row rank')
    polys = [[row[s * (D + 1) : (s + 1) * (D + 1)] for s in range(3)] for row in Frows]
    C = fmpq_mat(
        [
            [
                c
                for P in row
                for k in range(D + 1)
                for c in coords(mul(monomial(e), P[k] if k < len(P) else ZERO))
            ]
            for row in polys
            for e in range(20)
        ]
    )
    EV = fmpq_mat(
        [
            [c for P in row for c in coords(mul(monomial(e), evaluate(P, beta)))]
            for row in polys
            for e in range(20)
        ]
    )
    emit(
        'integral_preimage_start',
        h=h,
        a=a,
        D=D,
        dimension=C.nrows(),
        coefficient_columns=C.ncols(),
        degrees=deg,
    )
    # Exact integral coefficients are the dual of the lattice of columns of C.
    pcols = [20 * j + e for j in pivot_columns for e in range(20)]
    require(
        all(
            C[i, j] == int(i == k)
            for i in range(C.nrows())
            for k, j in enumerate(pcols)
        ),
        'canonical polynomial coefficients are all integral parameter coordinates',
    )
    V = integral_coefficients(C)
    IC = V * C
    require(
        all(x.q == 1 for x in IC.entries()),
        'all polynomial coefficients are integral in O',
    )
    emit(
        'integral_preimage_done',
        coefficient_bits=max(abs(int(x)).bit_length() for x in IC.entries()),
    )
    return dict(
        C=C,
        V=V,
        IC=IC,
        EV=EV,
        deg=deg,
        beta=beta,
        N=N,
        pcols=pcols,
        field_rows=len(polys),
    )


def run(h, a, D):
    cm = coefficient_module(h, a, D)
    C, V, IC, EV, deg, beta, N = (
        cm[k] for k in ('C', 'V', 'IC', 'EV', 'deg', 'beta', 'N')
    )
    J, JT = row_lattice(V * EV, transform=True, lll_basis=True)
    JP = JT * IC
    require(
        all(x.q == 1 for x in JP.entries()),
        'joint evaluation basis has integral polynomial witnesses',
    )
    emit(
        'joint_evaluation_done',
        logcov=logq(abs(J.det())),
        witness_bits=max(abs(int(x)).bit_length() for x in JP.entries()),
    )
    data = build(h, a)
    L = data['L']
    # (N intersection J)^* = N^* + J^* in the same physical coordinates.
    NI = L.inv().transpose()
    JI = J.inv().transpose()
    S = row_lattice(
        fmpq_mat([[X[i, j] for j in range(60)] for X in (NI, JI) for i in range(60)])
    )
    B = S.inv().transpose()
    Z = B * L.inv()
    ZJ = B * J.inv()
    require(
        all(x.q == 1 for x in Z.entries()),
        'joint sublattice belongs to the actual full source',
    )
    require(
        all(x.q == 1 for x in ZJ.entries()),
        'joint sublattice belongs to the complete integral evaluation image',
    )
    idx = abs(Z.det())
    require(idx.q == 1, 'exact full-source intersection index')
    CC = []
    for i in range(60):
        A = sum((monomial(j) * L[i, j] for j in range(20)), ZERO)
        CC.append(
            [
                project(mul(A, monomial(e))) - w * project(A)
                for e, w in zip([3, 8, 11, 15, 16], [1, 2, 2, 2, 2])
            ]
        )
    CC = fmpq_mat(CC)
    I0 = row_lattice(CC)
    I1 = row_lattice(Z * CC)
    didx = abs(I1.det() / I0.det())
    idy = idx / didx
    require(
        didx.q == idy.q == 1,
        'exact descended intersection index via image exact sequence',
    )
    away = int(idy)
    for p in (2, a):
        away //= p ** vp_int(away, p)
    Bphys = B
    aorder = min(
        vp_int(int(Bphys[i, j]), 2) for i in range(60) for j in range(20) if Bphys[i, j]
    )
    WP = ZJ * JP
    require(
        all(x.q == 1 for x in WP.entries()),
        'complete source-intersection polynomial witnesses integral',
    )
    # Evaluate witnesses directly, independent of their preceding basis chain.
    evmap = fmpq_mat(60 * (D + 1), 60)
    for s in range(3):
        for k in range(D + 1):
            for e in range(20):
                cs = coords(mul(monomial(e), power(beta, k)))
                for j in range(20):
                    evmap[20 * ((D + 1) * s + k) + e, 20 * s + j] = cs[j]
    require(
        WP * evmap == B,
        'actual field source values recovered by evaluating the full polynomial witnesses',
    )
    result = dict(
        h=h,
        a=a,
        D=D,
        grid=N,
        field_rows=cm['field_rows'],
        degree_profile=deg,
        source_index=str(idx),
        source_index_log=logq(idx),
        descended_index=str(idy),
        descended_index_log=logq(idy),
        descended_two_order=vp_int(int(idy), 2),
        descended_a_order=vp_int(int(idy), a),
        descended_away_index_log=logq(fmpq(away)),
        A_two_order=aorder,
        actual_quotient_mean_log=logq(data['Q'].det()) / 110,
        joint_quotient_mean_log=(logq(data['Q'].det()) / 2 + logq(idy)) / 55,
        saturated_quotient_mean_log=(logq(data['Q'].det()) / 2 + logq(fmpq(away))) / 55,
        full_polynomial_witness_bits=max(
            abs(int(x)).bit_length() for x in WP.entries()
        ),
    )
    emit('joint_result', **result)
    return result
