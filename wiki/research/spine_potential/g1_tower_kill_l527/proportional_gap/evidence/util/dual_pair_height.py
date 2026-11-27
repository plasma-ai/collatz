"""B-pair fractional ideal and a fully paid exact-metric height threshold."""

from __future__ import annotations

import json
import math
import time

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat

from util.asymmetric_windows import coords, monomial, mul, require
from util.covolume_determinants import norm
from util.covolume_dual import build, logq, reduce_gram


def emit(**kw):
    print(json.dumps(kw), flush=True)


def ideal(rows, closure=False):
    if closure:
        rows = [
            coords(mul(fmpq_poly(row), monomial(e))) for row in rows for e in range(20)
        ]
    M = fmpq_mat(rows)
    den = math.lcm(*(int(x.q) for x in M.entries()))
    I = fmpz_mat([[int(M[i, j] * den) for j in range(20)] for i in range(M.nrows())])
    H = I.hnf()
    B = fmpq_mat([[H[i, j] / fmpq(den) for j in range(20)] for i in range(20)])
    require(B.det() != 0, 'nonzero field ideal')
    Bt = B.inv()
    require(all(x.q == 1 for x in (M * Bt).entries()), 'exact ideal inclusion')
    shifted = fmpq_mat(
        [
            coords(mul(monomial(1), fmpq_poly([B[i, j] for j in range(20)])))
            for i in range(20)
        ]
    )
    require(
        all(x.q == 1 for x in (shifted * Bt).entries()), 'B projection is an O ideal'
    )
    return B, abs(B.det())


def main(h, a, count):
    start = time.monotonic()
    d = build(h, a)
    ids = [i for i in range(60) if all(d['EL'][i, j] == 0 for j in range(60, 65))]
    ins = fmpq_mat([[int(j == ids[i]) for i in range(55)] for j in range(60)])
    ext = fmpq_mat(d['ET']).inv() * ins
    require(all(x.q == 1 for x in ext.entries()), 'integral dual extension')
    phys = d['L'].inv() * ext
    J = fmpq_mat(
        [
            [
                phys[20 * s + (20 - e if e else 0), j] / (40 if e else 20)
                for j in range(55)
            ]
            for s in [1, 2]
            for e in range(20)
        ]
    )
    B, NJ = ideal(
        [
            [J[i, j] for i in range(20 * s, 20 * s + 20)]
            for j in range(55)
            for s in range(2)
        ]
    )
    gain = J * d['Q'] * J.transpose()
    gain2 = max(gain[i, i] for i in range(40))
    loggain = logq(gain2) / 2
    cost = math.log2(40) + loggain - logq(NJ) / 20
    emit(
        stage='pair_ideal',
        h=h,
        a=a,
        ideal_norm_log_mean=logq(NJ) / 20,
        gain_log=loggain,
        paid_height_cost=cost,
        normalized_cost=cost / h**2,
        seconds=time.monotonic() - start,
    )
    if count:
        T, G, lens = reduce_gram(d['Q'].inv(), passes=60)
        JT = J * fmpq_mat(T.transpose())
        for j in range(min(count, 55)):
            pair = [[JT[20 * s + e, j] for e in range(20)] for s in range(2)]
            Ig, Ng = ideal(pair, closure=True)
            require(
                all(x.q == 1 for x in (Ig * B.inv()).entries()),
                'pair ideal lies in universal B ideal',
            )
            norms = [abs(norm(fmpq_poly(p))) for p in pair]
            require(any(norms), 'nonzero B pair in every retained short dual')
            require(
                (1600 * gain2 * G[j, j]) ** 10 >= max(norms),
                'the exact paid ideal-height lower bound is below the actual dual norm',
            )
            lower = max(logq(x) for x in norms if x) / 20 - logq(Ng) / 20
            upper = (
                math.log2(40)
                + logq(max(abs(x) for p in pair for x in p))
                - logq(Ng) / 20
            )
            ratio_index = Ng / NJ
            require(ratio_index.q == 1, 'B ideal index is an integer')
            emit(
                stage='pair_height',
                h=h,
                a=a,
                row=j,
                dual_loglength=lens[j],
                height_lower=lower,
                height_upper=upper,
                ideal_index_log_mean=logq(ratio_index) / 20,
                universal_dual_lower=lower - cost,
                seconds=time.monotonic() - start,
            )
    emit(stage='done', h=h, a=a, seconds=time.monotonic() - start)
