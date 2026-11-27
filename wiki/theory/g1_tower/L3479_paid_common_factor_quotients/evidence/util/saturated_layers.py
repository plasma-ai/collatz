"""First test of the repaired exact-root recursion after 3-saturation."""

import json
from flint import fmpq, fmpq_mat, fmpz_mat
from .projected_layers import short, content, gauss, log2, lib
from .integral_phases import ceil_half_log
from .prefix_saturation import saturated


def run(n, s, t, tape):
    h, E, Q, V, out = saturated(n, t, tape, with_basis=True)
    ratio = content(n, t, tape) // content(n, s, tape)
    scale = ratio & -ratio
    Es = short.source(n, tape, s)[3]
    G = fmpq_mat(Q * Q.transpose())
    out = dict(
        n=n,
        s=s,
        t=t,
        tape=tape,
        E_t=E,
        E_s=Es,
        index3=out['three_index_exponent'],
        scale2_bits=scale.bit_length() - 1,
        rank=Q.nrows(),
    )
    if Q.nrows() == 1:
        lib.ck(
            G[0, 0] * scale**2 > fmpq(2) ** (2 * Es),
            'exact certificate: G[0, 0] * scale ** 2 > fmpq(2) ** (2 * Es)',
        )
        out.update(terminal_start_logQ=log2(G[0, 0]) / 2 + scale.bit_length() - 1)
    else:
        N = fmpq_mat(V.transpose()) * G.inv() * fmpq_mat(V)
        HV, T = V.hnf(transform=True)
        lib.ck(
            T * V == HV and abs(T.det()) == 1,
            'exact certificate: T * V == HV and abs(T.det()) == 1',
        )
        H = fmpz_mat([[HV[i, j] for j in range(2)] for i in range(2)])
        PG = fmpq_mat(H) * N.inv() * fmpq_mat(H.transpose())
        _, _, aa, bb, _, _ = gauss(PG)
        lib.ck(
            bb * scale**2 < fmpq(2) ** (2 * Es),
            'exact certificate: bb * scale ** 2 < fmpq(2) ** (2 * Es)',
        )
        out.update(
            mu1_start_log=log2(aa) / 2 + scale.bit_length() - 1,
            mu2_start_log=log2(bb) / 2 + scale.bit_length() - 1,
        )
    return out
