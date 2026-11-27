"""Finite joint coefficient module after the exact (A,C) projection."""

from __future__ import annotations

import json
import math
import time

from util.joint_module import coefficient_module, row_lattice
from util.scalar_profiles import Q, build, fmpq, fmpq_mat, fmpz_mat, nzhnf, rows


def main(D):
    start = time.monotonic()
    h = 6
    a = 3
    cm = coefficient_module(h, a, D)
    IC = cm['IC']
    E = cm['V'] * cm['EV']
    P = fmpq_mat(60, 40)
    for j in range(20):
        P[j, j] = 1
        P[j, 20 + j] = fmpq(1, 2**10)
        P[20 + j, 20 + j] = fmpq(1, a**10)
        P[40 + j, 20 + j] = -fmpq(1, 2**10)
    E = E * P
    den = math.lcm(*(int(x.q) for x in E.entries()))
    EZ = fmpz_mat([[int(x * den) for x in row] for row in rows(E)])
    ER, ET = EZ.lll(transform=True)
    if not (ET * EZ == ER and abs(ET.det()) == 1):
        raise ValueError(
            'exact scalar obligation: ET * EZ == ER and abs(ET.det()) == 1'
        )
    live = [i for i, row in enumerate(rows(ER)) if any(row)]
    dead = [i for i, row in enumerate(rows(ER)) if not any(row)]
    if not len(live) == 40:
        raise ValueError('exact scalar obligation: len(live) == 40')
    J = fmpq_mat([[fmpq(ER[i, j], den) for j in range(40)] for i in live])
    T = fmpq_mat([[ET[i, j] for j in range(E.nrows())] for i in live])
    K = fmpz_mat([[ET[i, j] for j in range(E.nrows())] for i in dead])
    if not T * E == J:
        raise ValueError('exact scalar obligation: T * E == J')
    s = build(6, 3, 1, True)
    Phi = fmpz_mat([[int(x) for x in row] for row in rows(s['phi'])])
    N = nzhnf(Phi)
    Z = fmpq_mat(N) * J.inv()
    contained = all((x.q == 1 for x in Z.entries()))
    NI = fmpq_mat(N).inv().transpose()
    JI = J.inv().transpose()
    dual = row_lattice(fmpq_mat(rows(NI) + rows(JI)))
    inter = dual.inv().transpose()
    index = abs((inter * fmpq_mat(N).inv()).det())
    out = dict(
        h=h,
        a=a,
        D=D,
        coefficient_rank=IC.nrows(),
        source_rank=40,
        actual_source_contained=contained,
        intersection_index=str(index),
        intersection_index_log=Q.log2q(index),
    )
    print(json.dumps(dict(stage='projected_image', **out)), flush=True)
    if not contained:
        return out
    if not (
        K.nrows() == IC.nrows() - 40 and fmpq_mat(K) * E == fmpq_mat(K.nrows(), 40)
    ):
        raise ValueError(
            'exact scalar obligation: K.nrows() == IC.nrows() - 40 and fmpq_mat(K) * E == fmpq_mat(K.nrows(), 40)'
        )
    KB = fmpq_mat(K) * IC
    if not all((x.q == 1 for x in KB.entries())):
        raise ValueError(
            'exact scalar obligation: all((x.q == 1 for x in KB.entries()))'
        )
    print(json.dumps(dict(stage='projected_kernel_reduce', rank=K.nrows())), flush=True)
    KR, U = fmpz_mat([[int(x) for x in row] for row in rows(KB)]).lll(transform=True)
    if not (
        abs(U.det()) == 1
        and U * fmpz_mat([[int(x) for x in row] for row in rows(KB)]) == KR
    ):
        raise ValueError(
            'exact scalar obligation: abs(U.det()) == 1 and U * fmpz_mat([[int(x) for x in row] for row in rows(KB)]) == KR'
        )
    gk = KR * KR.transpose()
    rank = K.nrows()
    cover = fmpq(rank * rank, 4) * max((int(gk[i, i]) for i in range(rank)))
    print(
        json.dumps(
            dict(stage='projected_kernel_reduced', cover_log=Q.log2q(cover) / 2)
        ),
        flush=True,
    )
    L = J.inv() * T * IC
    if not L.nrows() == 40:
        raise ValueError('exact scalar obligation: L.nrows() == 40')
    B = fmpq_mat([[fmpq(x) for x in row] for row in rows(s['B'])])
    G = fmpq_mat([[fmpq(x) for x in row] for row in rows(s['G'])])
    lift = B * L
    Gram = lift * lift.transpose()
    solved = G.solve(Gram)
    tr = sum((solved[i, i] for i in range(35)))
    out.update(
        kernel_rank=rank,
        cover_log_upper=Q.log2q(cover) / 2,
        explicit_original_Q35_operator_log_upper=Q.log2q(tr) / 2,
        normalized_operator_log_upper=Q.log2q(tr) / 2 - s['X0'],
        seconds=time.monotonic() - start,
    )
    out['cover_squared'] = str(cover)
    print(json.dumps(dict(stage='projected_joint_result', **out)), flush=True)
    return out
