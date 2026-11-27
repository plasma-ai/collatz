"""Exact lift obstructions and a tested Dirichlet-multiple repair."""

import json
import math
import time
from flint import fmpq, fmpq_mat, fmpz_mat
from .projected_layers import short, lib, gauss, content, log2


def nearest(q):
    q = fmpq(q)
    return (2 * int(q.p) + int(q.q)) // (2 * int(q.q))


def ceil_half_log(q):
    q = fmpq(q)
    k = (int(q.p).bit_length() - int(q.q).bit_length()) // 2
    while fmpq(2) ** (2 * k) < q:
        k += 1
    while fmpq(2) ** (2 * k - 2) >= q:
        k -= 1
    return k


def build(n, s, tape):
    _, h, W, E = short.source(n, tape, s)
    rows = short.matrix(h, W, range(4 * n - s, 5 * n), range(len(W)))
    B = lib.reduce_paid(lib.kernel(rows), W)
    qp = [short.pair(n, s, h, W, u) for u in B]
    Q = fmpz_mat([q for q, p, r in qp])
    V = fmpz_mat([[sum(q), sum(p)] for q, p, r in qp])
    return (h, E, Q, V)


def run(tape):
    tick = time.monotonic()
    n, s = (10, 2)
    h, E, Q, V = build(n, s, tape)
    _, _, Qnext, Vnext = build(n, s + 1, tape)
    ratio = content(n, s + 1, tape) // content(n, s, tape)
    K = []
    for i in range(Qnext.nrows()):
        row = [int(Qnext[i, j]) * ratio for j in range(Qnext.ncols())]
        K.append(
            [row[0]] + [row[j] - row[j - 1] for j in range(1, len(row))] + [-row[-1]]
        )
    K = fmpz_mat(K)
    G = fmpq_mat(Q * Q.transpose())
    Gi = G.inv()
    X = fmpq_mat(K * Q.transpose()) * Gi
    lib.ck(
        all((X[i, j].q == 1 for i in range(X.nrows()) for j in range(X.ncols()))),
        'exact certificate: all((X[i, j].q == 1 for i in range(X.nrows()) for j in range(X.ncols())))',
    )
    Xi = fmpz_mat([[int(X[i, j]) for j in range(X.ncols())] for i in range(X.nrows())])
    lib.ck(
        Xi * Q == K and (not any(Xi * V)),
        'exact certificate: Xi * Q == K and (not any(Xi * V))',
    )
    H, T = V.hnf(transform=True)
    lib.ck(
        T * V == H and abs(T.det()) == 1,
        'exact certificate: T * V == H and abs(T.det()) == 1',
    )
    HV = fmpz_mat([[H[i, j] for j in range(2)] for i in range(2)])
    combined = fmpz_mat(
        [[T[i, j] for j in range(T.ncols())] for i in range(2)]
        + [[Xi[i, j] for j in range(Xi.ncols())] for i in range(Xi.nrows())]
    )
    lib.ck(abs(combined.det()) == 1, 'exact certificate: abs(combined.det()) == 1')
    N = fmpq_mat(V.transpose()) * Gi * fmpq_mat(V)
    PG = fmpq_mat(HV) * N.inv() * fmpq_mat(HV.transpose())
    u, v, aa, bb, ab, steps = gauss(PG)
    GK = fmpq_mat(K * K.transpose())
    GKi = GK.inv()
    k = K.nrows()
    Bbits = [ceil_half_log(GK[i, i]) for i in range(k)]
    mbits = ceil_half_log(bb)
    pad = (2 * k - 1).bit_length()
    Rbits = math.ceil((mbits + sum(Bbits) + k * pad + 1) / (k + 1))
    while True:
        bins = [max(0, b - Rbits + pad) for b in Bbits]
        if mbits + sum(bins) <= Rbits - 1:
            break
        Rbits += 1
    lib.ck(
        all(
            (
                fmpq(2) ** (2 * (Rbits + e)) >= 4 * k * k * GK[i, i]
                for i, e in enumerate(bins)
            )
        ),
        'exact certificate: all((fmpq(2) ** (2 * (Rbits + e)) >= 4 * k * k * GK[i, i] for i, e in enumerate(bins)))',
    )
    lib.ck(
        bb * fmpq(2) ** (2 * sum(bins)) <= fmpq(2) ** (2 * Rbits - 2),
        'exact certificate: bb * fmpq(2) ** (2 * sum(bins)) <= fmpq(2) ** (2 * Rbits - 2)',
    )
    full_pad = math.ceil(math.log2(1.25 * math.sqrt(Q.ncols())))
    lib.ck(
        25 * Q.ncols() <= 16 * 2 ** (2 * full_pad),
        'exact certificate: 25 * Q.ncols() <= 16 * 2 ** (2 * full_pad)',
    )
    out = dict(
        tape=tape,
        n=n,
        s=s,
        E=E,
        kernel_rank=k,
        kernel_norm_upper_bits=Bbits,
        projected_mu2_upper_bits=mbits,
        ray_euclidean_upper_bits=Rbits,
        ray_full_norm_upper_bits=Rbits + full_pad,
        ray_gain_lower=E - Rbits - full_pad,
        bins_log2=bins,
        multiplier_upper_bits=sum(bins),
        exact_kernel_saturation=True,
        classes=[],
    )
    for uvec, norm2 in [(u, aa), (v, bb)]:
        coef = [
            uvec[0] * int(T[0, j]) + uvec[1] * int(T[1, j]) for j in range(T.ncols())
        ]
        lift = fmpz_mat([coef]) * Q
        phase = fmpq_mat(lift * K.transpose()) * GKi
        residues = [phase[0, i] - nearest(phase[0, i]) for i in range(k)]
        lowers = [residues[i] ** 2 / GKi[i, i] for i in range(k)]
        bound = max(lowers)
        lib.ck(
            bound > fmpq(2) ** (2 * E), 'exact certificate: bound > fmpq(2) ** (2 * E)'
        )
        coeff = [nearest(phase[0, i]) for i in range(k)]
        reduced = lift - fmpz_mat([coeff]) * K
        q = [int(reduced[0, j]) for j in range(reduced.ncols())]
        p = lib.prefix(q, h, 4 * n - s)
        lib.ck(
            [sum(q), sum(p)]
            == [sum((uvec[i] * int(HV[i, j]) for i in range(2))) for j in range(2)],
            'exact certificate: [sum(q), sum(p)] == [sum((uvec[i] * int(HV[i, j]) for i in range(2))) for j in range(2)]',
        )
        out['classes'].append(
            dict(
                projected_log_norm=log2(norm2) / 2,
                lift_lower_logQ=log2(bound) / 2,
                dual_obstruction_above_E=True,
                rounded_lift_full_bits=sum(map(abs, q + p)).bit_length(),
                phase_distance_log2=[log2(abs(z)) for z in residues],
            )
        )
    out['seconds'] = time.monotonic() - tick
    return out
