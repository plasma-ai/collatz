"""Price exact Gauss classes and selected multiples after prefix saturation."""

import json
import math
from flint import fmpq, fmpq_mat, fmpz_mat
from .projected_layers import content, gauss, log2, lib
from .integral_phases import ceil_half_log, nearest
from .prefix_saturation import saturated


def run(tape):
    n, s = (10, 2)
    h, E, Q, V, _ = saturated(n, s, tape, with_basis=True)
    _, _, Qnext, _, _ = saturated(n, s + 1, tape, with_basis=True)
    ratio = content(n, s + 1, tape) // content(n, s, tape)
    ratio = ratio & -ratio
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
    lib.ck(all((x.q == 1 for x in X)), 'exact certificate: all((x.q == 1 for x in X))')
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
    while mbits + sum((max(0, b - Rbits + pad) for b in Bbits)) > Rbits - 1:
        Rbits += 1
    bins = [max(0, b - Rbits + pad) for b in Bbits]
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
    lib.ck(Rbits + full_pad < E, 'exact certificate: Rbits + full_pad < E')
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
        bound = max((residues[i] ** 2 / GKi[i, i] for i in range(k)))
        reduced = lift - fmpz_mat([[nearest(phase[0, i]) for i in range(k)]]) * K
        q = [int(reduced[0, j]) for j in range(reduced.ncols())]
        p = lib.prefix(q, h, 4 * n - s)
        lib.ck(
            [sum(q), sum(p)]
            == [sum((uvec[i] * int(HV[i, j]) for i in range(2))) for j in range(2)],
            'exact certificate: [sum(q), sum(p)] == [sum((uvec[i] * int(HV[i, j]) for i in range(2))) for j in range(2)]',
        )
        lib.ck(
            sum(map(abs, q + p)) < 2**E,
            'exact certificate: sum(map(abs, q + p)) < 2 ** E',
        )
        out['classes'].append(
            dict(
                projected_log_norm=log2(norm2) / 2,
                lift_lower_logQ=log2(bound) / 2,
                rounded_lift_full_bits=sum(map(abs, q + p)).bit_length(),
            )
        )
    return out
