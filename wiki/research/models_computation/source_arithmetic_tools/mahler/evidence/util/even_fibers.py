"""Exact full-module source-image and integral-fiber certificates."""

from __future__ import annotations

import json
import math
from fractions import Fraction as F

from flint import fmpq_mat, fmpq_poly, fmpz_mat

from . import newton_polynomials as np, polynomial_images as pi
from .even_common import BASE, demand, modrank, pairprice, pc


def ff(x):
    return F(int(x.numerator), int(x.denominator))


def gram2(q, a, b):
    return sum(F(a[i]) * q[i][j] * b[j] for i in range(2) for j in range(2))


def dyadic_lower(square):
    # square=N*max_i ||f_i||^2, so every nonzero image has ||P||_inf>=square^-1/2.
    demand(square > 0, 'positive dual norm')
    k = (square.denominator.bit_length() - square.numerator.bit_length()) // 2
    while square * F(2) ** (2 * k) > 1:
        k -= 1
    while square * F(2) ** (2 * (k + 1)) <= 1:
        k += 1
    return k


def metric(B, Z, label, expected):
    G = B * B.transpose()
    Gq = fmpq_mat(G)
    GI = Gq.inv()
    diag = [ff(GI[i, i]) for i in range(GI.nrows())]
    max_i = max(range(len(diag)), key=diag.__getitem__)
    all_bound = dyadic_lower(B.ncols() * diag[max_i])
    rowmax = [max(abs(int(x)) for x in row) for row in B.tolist()]
    dual = Gq.solve(fmpq_mat(Z))
    Q = fmpq_mat(Z.transpose()) * dual
    q = [[ff(Q[i, j]) for j in range(2)] for i in range(2)]
    U = [[int(x) for x in row] for row in expected['dual_change']]
    demand(
        abs(U[0][0] * U[1][1] - U[0][1] * U[1][0]) == 1,
        'entire dual lattice coordinate change',
    )
    vals = [gram2(q, u, u) for u in U]
    bound = dyadic_lower(B.ncols() * max(vals))
    chars = fmpz_mat(Z) * fmpz_mat(U).transpose()
    projection = Gq.solve(fmpq_mat(chars)).transpose() * fmpq_mat(B)
    demand(
        projection * fmpq_mat(B.transpose()) == fmpq_mat(chars.transpose()),
        'entire adjoint on every original basis vector',
    )
    reduced = fmpq_mat([[str(gram2(q, a, b)) for b in U] for a in U])
    demand(projection * projection.transpose() == reduced, 'exact ambient dual Gram')
    # A fixed integral image, in the changed coordinates, with a tiny rational
    # minimizer. Surjectivity gives integer preimages, but the first-minimum
    # bound applies to every one of them. This isolates the clearing bill.
    inv = reduced.inv()
    e = fmpq_mat([[1, 0]])
    minc = e * inv * fmpq_mat(chars.transpose()) * GI
    minp = minc * fmpq_mat(B)
    demand(minc * fmpq_mat(chars) == e, 'same entire integral image')
    minnorm = ff((minp * minp.transpose())[0, 0])
    demand(minnorm == ff(inv[0, 0]), 'exact continuous fiber minimum')
    small = dyadic_lower(minnorm)
    den = math.lcm(*(int(minc[0, j].denominator) for j in range(minc.ncols())))
    ints = [int(minc[0, j] * den) for j in range(minc.ncols())]
    cont = math.gcd(*ints)
    primitive = fmpz_mat([[x // cont for x in ints]]) * B
    demand(
        F(den, cont) >= F(2) ** (all_bound + small),
        'complete lattice-coordinate clearing bill',
    )
    ans = dict(
        label=label,
        width=B.ncols(),
        lower_coefficient_exponent=bound,
        all_vectors_lower_exponent=all_bound,
        all_vectors_dual_max_index=max_i,
        all_vectors_dual_max_squared_norm=str(diag[max_i]),
        basis_smallest_upper_bit_length=min(x.bit_length() for x in rowmax),
        dual_change=[[str(x) for x in u] for u in U],
        dual_gram=[[str(x) for x in row] for row in q],
        reduced_squared_norms=list(map(str, vals)),
        continuous_fiber_squared_norm=str(minnorm),
        continuous_fiber_upper_negative_exponent=small,
        integrality_gap_exponent=all_bound + small,
        continuous_fiber_lattice_denominator=str(den),
        continuous_fiber_lattice_content=str(cont),
        cleared_primitive_coefficient_bits=max(
            abs(int(x)).bit_length() for x in primitive.tolist()[0]
        ),
    )
    print(
        {
            k: ans[k]
            for k in [
                'label',
                'width',
                'lower_coefficient_exponent',
                'all_vectors_lower_exponent',
                'basis_smallest_upper_bit_length',
                'continuous_fiber_upper_negative_exponent',
                'integrality_gap_exponent',
                'cleared_primitive_coefficient_bits',
            ]
        },
        flush=True,
    )
    return ans


def one(item, rows, expected):
    n, d, J, D = item['parameters']
    B = fmpz_mat(rows)
    print('pair quotient start', n, d, J, D, 'rank', B.nrows(), flush=True)
    A = pi.equations(n, d, J, D)
    demand(
        A * B.transpose() == fmpz_mat(A.nrows(), B.nrows()),
        'all complete coefficient equations',
    )
    demand(B.nrows() + modrank(A) == A.ncols(), 'entire rational kernel')
    sn = B.snf()
    demand(all(sn[i, i] == 1 for i in range(B.nrows())), 'entire integer kernel')
    raw = []
    ev = []
    same = 0
    for row in rows:
        vals = [
            sum(F(row[j * (D + 1) + e]) * pc.q**e for e in range(D + 1)) * pc.z ** (-j)
            for j in range(d + 1)
        ]
        ev.append(vals)
        v = np.raw_pair(vals, J)
        raw.append(v)
        same += v[0] * v[1] > 0
    den = math.lcm(*(x.denominator for row in raw for x in row))
    integers = [[int(x * den) for x in row] for row in raw]
    gcd = math.gcd(*(x for row in integers for x in row))
    Y = fmpz_mat([[x // gcd for x in row] for row in integers])
    HH = Y.hnf()
    inds = [i for i in range(HH.nrows()) if any(HH[i, j] for j in range(2))]
    demand(len(inds) == 2, 'complete source-image rank two')
    H = fmpz_mat([[int(HH[i, j]) for j in range(2)] for i in inds])
    Zq = fmpq_mat(Y) * fmpq_mat(H).inv()
    demand(
        all(Zq[i, j].denominator == 1 for i in range(Zq.nrows()) for j in range(2)),
        'integral entire image coordinates',
    )
    Z = fmpz_mat([[int(Zq[i, j]) for j in range(2)] for i in range(Zq.nrows())])
    zz = Z.snf()
    demand(zz[0, 0] == zz[1, 1] == 1, 'image coordinates onto Z squared')
    # Exact kernel directions remain in B; no complement is substituted for the metric.
    evrank = fmpq_mat([[str(v) for v in row] for row in ev]).rank()
    free = fmpz_mat(
        [
            [row[j * (D + 1) + e] for j in range(n - 1, d + 1) for e in range(D + 1)]
            for row in rows
        ]
    )
    demand(
        free.rank() == B.nrows(),
        'first even pivot block makes free projection injective',
    )
    chosen = min(
        (i for i, v in enumerate(raw) if v[0] * v[1] > 0),
        key=lambda i: max(abs(x) for x in rows[i]),
    )
    PP = [
        fmpq_poly(rows[chosen][j * (D + 1) : (j + 1) * (D + 1)]) for j in range(d + 1)
    ]
    witness = pairprice(PP, n, J)
    witness.update(
        basis_index=chosen,
        coefficient_bits=max(abs(x).bit_length() for x in rows[chosen]),
    )
    demand(
        int(witness['pair'][0]) * int(witness['pair'][1]) > 0,
        'whole positive-original cone witness',
    )
    ans = dict(
        parameters=[n, d, J, D],
        rank=B.nrows(),
        evaluated_rank=evrank,
        zero_evaluation_rank=B.nrows() - evrank,
        zero_pair_rank=B.nrows() - 2,
        same_sign_basis_pairs=int(same),
        positive_witness=witness,
        global_pair_denominator=str(den),
        global_pair_content=str(gcd),
        image_hnf=[[str(x) for x in row] for row in H.tolist()],
        image_coordinates=[[str(x) for x in row] for row in Z.tolist()],
        metrics=[
            metric(B, Z, 'whole_coefficients', expected['metrics'][0]),
            metric(free, Z, 'free_tails', expected['metrics'][1]),
        ],
    )
    print(
        {
            k: witness[k]
            for k in ['basis_index', 'coefficient_bits', 'K', 'H', 'margin', 'useful']
        },
        flush=True,
    )
    print(
        {
            k: ans[k]
            for k in [
                'parameters',
                'rank',
                'evaluated_rank',
                'zero_evaluation_rank',
                'zero_pair_rank',
                'same_sign_basis_pairs',
            ]
        },
        flush=True,
    )
    return ans


def replay():
    records = json.loads((BASE / 'even_pair_fibers.json').read_text())
    demand(
        len(records) == 1 and records[0]['parameters'] == [5, 8, 13, 21],
        'fixed complete fiber domain',
    )
    expected = records[0]
    matches = [
        (item, rows)
        for item, rows in np.load_modules()
        if item['parameters'] == expected['parameters']
    ]
    demand(len(matches) == 1, 'original full coefficient basis located')
    actual = one(*matches[0], expected)
    demand(
        actual == expected, 'all exact fiber certificates and complete original prices'
    )
    return {
        key: actual[key]
        for key in ['parameters', 'rank', 'zero_evaluation_rank', 'zero_pair_rank']
    }
