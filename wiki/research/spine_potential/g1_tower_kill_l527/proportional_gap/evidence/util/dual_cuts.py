"""Exact restricted dual tests in the original input quotient metric."""

from __future__ import annotations

import json
import math
import time

from flint import fmpq, fmpq_mat, fmpz_mat

from util.asymmetric_windows import require
from util.covolume_dual import build, logq, reduce_gram
from util.dual_pair_height import ideal


def emit(**kw):
    print(json.dumps(kw), flush=True)


def integral_columns(D):
    out = fmpz_mat(D.nrows(), D.ncols())
    for j in range(D.ncols()):
        den = math.lcm(*(int(D[i, j].q) for i in range(D.nrows())))
        col = [int(D[i, j] * den) for i in range(D.nrows())]
        g = math.gcd(*col)
        require(g != 0, 'nonzero constraint column')
        for i, x in enumerate(col):
            out[i, j] = x // g
    return out


def main(h, a, passes):
    start = time.monotonic()
    d = build(h, a)
    ids = [i for i in range(60) if all(d['EL'][i, j] == 0 for j in range(60, 65))]
    ins = fmpq_mat([[int(j == ids[i]) for i in range(55)] for j in range(60)])
    ext = fmpq_mat(d['ET']).inv() * ins
    require(all(x.q == 1 for x in ext.entries()), 'integral extension of dual basis')
    require(
        fmpq_mat(d['R']) * ext
        == fmpq_mat([[int(i == j) for j in range(55)] for i in range(55)]),
        'dual extension restriction',
    )
    phys = d['L'].inv() * ext
    Qinv = d['Q'].inv()
    for kind in ['B0_zero', 'B1_zero', 'bank_ratio']:
        if kind == 'B0_zero':
            C = fmpq_mat([[phys[20 + j, i] for j in range(20)] for i in range(55)])
        elif kind == 'B1_zero':
            C = fmpq_mat([[phys[40 + j, i] for j in range(20)] for i in range(55)])
        else:
            beta10 = fmpq(a, 2) ** 10
            C = fmpq_mat(
                [
                    [phys[40 + j, i] + beta10 * phys[20 + j, i] for j in range(20)]
                    for i in range(55)
                ]
            )
        D = integral_columns(C)
        rank = D.rank()
        H, T = D.hnf(transform=True)
        require(T * D == H and abs(T.det()) == 1, 'exact unimodular HNF kernel')
        rows = [i for i in range(55) if all(H[i, j] == 0 for j in range(20))]
        R = fmpz_mat([[T[i, j] for j in range(55)] for i in rows])
        require(rank == 20, 'each retained cut has rank35')
        require(
            R.nrows() == 55 - rank and R * D == fmpz_mat(55 - rank, 20),
            'saturated dual cut',
        )
        RR, TT = R.lll(transform=True)
        require(
            RR == TT * R and abs(TT.det()) == 1, 'integer coordinate preconditioning'
        )
        R = RR
        G = fmpq_mat(R) * Qinv * fmpq_mat(R.transpose())
        mean = logq(G.det()) / (2 * G.nrows())
        emit(
            stage='restricted_mean',
            h=h,
            a=a,
            kind=kind,
            rank=G.nrows(),
            mean=mean,
            seconds=time.monotonic() - start,
        )
        pr = phys * fmpq_mat(R.transpose())
        block = 2 if kind == 'B0_zero' else 1
        J = fmpq_mat(
            [
                [
                    pr[20 * block + (20 - e if e else 0), j] / (40 if e else 20)
                    for j in range(G.nrows())
                ]
                for e in range(20)
            ]
        )
        BI, NI = ideal([[J[i, j] for i in range(20)] for j in range(G.nrows())])
        cg = J * G.inv() * J.transpose()
        gainlog = logq(max(cg[i, i] for i in range(20))) / 2
        residual = NI
        local = {}
        for p in set([2, a]):
            num = int(residual.p)
            den = int(residual.q)
            v = 0
            while num % p == 0:
                num //= p
                v += 1
            while den % p == 0:
                den //= p
                v -= 1
            residual = fmpq(num, den)
            local[str(p)] = v / 20
        emit(
            stage='directional_ideal',
            h=h,
            a=a,
            kind=kind,
            ideal_norm_log_mean=logq(NI) / 20,
            local_norm_mean=local,
            residual_log_mean=logq(residual) / 20,
            gain_log=gainlog,
            liouville_lower=logq(NI) / 20 - gainlog - math.log2(40),
            seconds=time.monotonic() - start,
        )
        if passes:
            U, red, lens = reduce_gram(G, passes=passes)
            require(
                red == fmpq_mat(U) * G * fmpq_mat(U.transpose()),
                'original exact cut metric retained',
            )
            Gi = red.inv()
            reciprocal = max(Gi[i, i] for i in range(Gi.nrows()))
            require(
                reciprocal < 1,
                'all nonzero vectors in this retained cut have norm greater than one',
            )
            lower = -logq(reciprocal) / 2
            emit(
                stage='restricted_result',
                h=h,
                a=a,
                kind=kind,
                mean=mean,
                loglength=[min(lens), max(lens)],
                certified_minimum_lower=lower,
                minimum_exceeds_one=bool(reciprocal < 1),
                threshold=-8 * h * h / 15,
                seconds=time.monotonic() - start,
            )
    emit(stage='done', h=h, a=a, seconds=time.monotonic() - start)
