"""Exact real relaxation and certified integer A-lift gap at fixed dyadic B pairs."""

from __future__ import annotations

import json
import math
import time

from flint import fmpq, fmpq_mat, fmpz_mat

from util.asymmetric_windows import expected, require
from util.covolume_dual import build, logq, reduce_gram


def emit(**kw):
    print(json.dumps(kw), flush=True)


def nint(x):
    return (2 * int(x.p) + int(x.q)) // (2 * int(x.q))


def main(h, a):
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
    den = math.lcm(*(int(x.q) for x in J.entries()))
    D = fmpz_mat([[int(J[j, i] * den) for j in range(40)] for i in range(55)])
    H, T = D.hnf(transform=True)
    require(T * D == H and abs(T.det()) == 1 and D.rank() == 40, 'full B-image HNF')
    H0 = fmpq_mat([[H[i, j] for j in range(40)] for i in range(40)])
    S = fmpq_mat([[T[i, j] for j in range(55)] for i in range(40)])
    R = fmpz_mat([[T[i, j] for j in range(55)] for i in range(40, 55)])
    require(R * D == fmpz_mat(15, 40), 'rank15 pure-A kernel')
    RR, U = R.lll(transform=True)
    require(RR == U * R and abs(U.det()) == 1, 'integral pure-A preconditioning')
    R = RR
    Qinv = d['Q'].inv()
    G = fmpq_mat(R) * Qinv * fmpq_mat(R.transpose())
    U, GG, ll = reduce_gram(G, passes=40)
    R = U * R
    require(
        GG == fmpq_mat(R) * Qinv * fmpq_mat(R.transpose()), 'exact pure-A fiber metric'
    )
    G = GG
    Gi = G.inv()
    k = d['m'] + h + 1
    vals = [
        20 * ((expected(h, d['m'], delta)[4] + 19) // 20)
        + 26 * (k * (k - 1) // 2 - 2 * h * k)
        + b * (k - 2 * h)
        for delta in range(-d['D'], d['D'] + 2)
        for b in [295, 275]
    ]
    n = min(vals) // 20
    emit(
        stage='fiber_setup',
        h=h,
        a=a,
        n=n,
        pure_A_loglength=[min(ll), max(ll)],
        seconds=time.monotonic() - start,
    )
    for pair in [(1, 0), (1, 1)]:
        beta = fmpq_mat(
            [
                [
                    fmpq(pair[s], 20 * (1 << n)) if e == 0 else 0
                    for s in range(2)
                    for e in range(20)
                ]
            ]
        )
        c = beta * den * H0.inv()
        require(
            all(x.q == 1 for x in c.entries()),
            'dyadic B pair has an integral source-dual lift',
        )
        v = c * S
        require(
            all(x.q == 1 for x in v.entries()) and v * J.transpose() == beta,
            'exact integral lift with prescribed B pair',
        )
        b = v * Qinv * fmpq_mat(R.transpose())
        center = -b * Gi
        perpendicular = v + center * fmpq_mat(R)
        relaxed = (perpendicular * Qinv * perpendicular.transpose())[0, 0]
        require(relaxed > 0, 'nonzero B pair has positive real relaxed norm')
        require(
            perpendicular * Qinv * fmpq_mat(R.transpose()) == fmpq_mat(1, 15),
            'orthogonal real minimizer',
        )
        rounds = [nint(center[0, i]) for i in range(15)]
        dist = [abs(center[0, i] - rounds[i]) for i in range(15)]
        lower = relaxed + max(dist[i] ** 2 / Gi[i, i] for i in range(15))
        row = v + fmpq_mat([rounds]) * fmpq_mat(R)
        upper = (row * Qinv * row.transpose())[0, 0]
        require(
            lower <= upper,
            'certified fixed-fiber lower bound is below explicit upper bound',
        )
        # Prove the displayed finite logarithmic lower bound without rounded logs.
        exponents = {(3, 6): (538, 537), (3, 12): (1801, 1801), (5, 6): (791, 791)}
        require((a, h) in exponents, 'finite gluing-fiber certificate domain')
        exact_exp = exponents[a, h][0 if pair == (1, 0) else 1]
        require(lower > fmpq(2) ** (2 * exact_exp), 'exact dyadic lower certificate')
        emit(
            stage='fiber_result',
            h=h,
            a=a,
            pair=pair,
            n=n,
            relaxed_loglength=logq(relaxed) / 2,
            integer_fiber_lower=logq(lower) / 2,
            integer_fiber_upper=logq(upper) / 2,
            exact_lower_exponent=exact_exp,
            seconds=time.monotonic() - start,
        )
    emit(stage='done', h=h, a=a, seconds=time.monotonic() - start)
