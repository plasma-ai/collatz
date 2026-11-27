"""Reduce the exact 55-dimensional quotient in its input-induced metric."""

from __future__ import annotations

import json
import math
import os
import time

from flint import fmpq_mat

from util.asymmetric_transfer import connection, scale
from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    expected,
    fmpq,
    fmpz_mat,
    forms,
    inv,
    log2int,
    monomial,
    mul,
    primitive,
    project,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(h, a=3, certificate=False, passes=6, construction_only=False):
    start = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    ds = list(range(-D, D + 2))
    k = len(ds)
    n = 20 * k
    cs = [[ONE, ZERO, ZERO], [ZERO, ONE, ZERO], [ZERO, ZERO, ONE]]
    relations = []
    for d in range(-D, D - 1):
        gam, _ = connection(h, m, d, a)
        cs.append(
            [
                -mul(
                    sum((mul(gam[j], cs[-3 + j][i]) for j in range(3)), ZERO),
                    inv(gam[3]),
                )
                for i in range(3)
            ]
        )
        relations.append(gam)
    ss = [scale(h, m, d, a) for d in ds]
    fs = [forms(h, m, d, a) for d in ds]
    AC = [[ss[j] * f[0], ss[j] * f[1]] for j, f in enumerate(fs)]
    X = [max(abs(int(c)) for x in ff for c in coords(x)).bit_length() for ff in AC]
    wt = [1 << X[i // 20] - min(X) for i in range(n)]
    C = [[x * ss[j] / ss[i] for i, x in enumerate(col)] for j, col in enumerate(cs)]
    for j, col in enumerate(C):
        for component in [0, 1]:
            require(
                sum((mul(col[i], AC[i][component]) for i in range(3)), ZERO)
                == AC[j][component],
                'Exact obligation: sum((mul(col[i], AC[i][component]) for i in range(3)), ZERO) == AC[j][component]',
            )
            require(
                sum((mul(col[i], ss[i] * fs[i][2][component]) for i in range(3)), ZERO)
                == ss[j] * fs[j][2][component],
                'Exact obligation: sum((mul(col[i], ss[i] * fs[i][2][component]) for i in range(3)), ZERO) == ss[j] * fs[j][2][component]',
            )
    den = math.lcm(*(int(c.q) for col in C for x in col for c in coords(x)))
    M = fmpz_mat(
        [
            [int(c * den) for x in col for c in coords(mul(monomial(j), x))]
            for col in C
            for j in range(20)
        ]
    )
    H = M.hnf()
    B = fmpz_mat([[H[i, j] for j in range(60)] for i in range(60)])
    require(B.det() != 0, 'Exact obligation: B.det() != 0')
    Zq = fmpq_mat(M) * fmpq_mat(B).inv()
    require(
        all(Zq[i, j].q == 1 for i in range(n) for j in range(60)),
        'Exact obligation: all((Zq[i, j].q == 1 for i in range(n) for j in range(60)))',
    )
    Z = fmpz_mat([[int(Zq[i, j]) for j in range(60)] for i in range(n)])
    require(Z * B == M, 'Exact obligation: Z * B == M')
    ex = [3, 8, 11, 15, 16]
    weights = [1, 2, 2, 2, 2]
    DA = fmpz_mat(
        [
            [
                int(
                    project(mul(mul(monomial(j), A), monomial(e)))
                    - w * project(mul(monomial(j), A))
                )
                for e, w in zip(ex, weights)
            ]
            for A, C0 in AC[:3]
            for j in range(20)
        ]
    )
    DB = B * DA
    require(
        DB.rank() == 5,
        'the source image retains all five independent descent equations',
    )
    for j in range(5):
        g = math.gcd(*(int(DB[i, j]) for i in range(60)))
        require(g, 'Exact obligation: g')
        for i in range(60):
            DB[i, j] //= g
    penalty = 1 << max(abs(int(x)).bit_length() for x in DB.entries()) + 300
    emb = fmpz_mat(
        [
            [int(i == j) if j < 60 else int(DB[i, j - 60]) * penalty for j in range(65)]
            for i in range(60)
        ]
    )
    print(
        json.dumps(
            dict(
                stage='source_kernel',
                pid=os.getpid(),
                h=h,
                seconds=round(time.monotonic() - start, 3),
            )
        ),
        flush=True,
    )
    EL, ET = emb.lll(transform=True)
    require(
        ET * emb == EL and abs(int(ET.det())) == 1,
        'Exact obligation: ET * emb == EL and abs(int(ET.det())) == 1',
    )
    R = fmpz_mat(
        [
            [EL[i, j] for j in range(60)]
            for i in range(60)
            if all(EL[i, j] == 0 for j in range(60, 65))
        ]
    )
    require(
        R.nrows() == 55 and fmpz_mat(55, 5) == R * DB,
        'Exact obligation: R.nrows() == 55 and R * DB == fmpz_mat(55, 5)',
    )
    wmax = max(wt)
    ZW = fmpz_mat(
        [[Z[i, j] * (wmax // wt[i]) ** 2 for j in range(60)] for i in range(n)]
    )
    G = Z.transpose() * ZW
    print(
        json.dumps(
            dict(
                stage='inverse',
                pid=os.getpid(),
                h=h,
                n=n,
                seconds=round(time.monotonic() - start, 3),
            )
        ),
        flush=True,
    )
    Q = fmpq_mat(R) * fmpq_mat(G).inv() * fmpq_mat(R.transpose()) * wmax**2
    if h <= 12:
        descent_q = fmpq_mat(M) * fmpq_mat(DA) * fmpq(1, den)
        require(
            all(descent_q[i, j].q == 1 for i in range(n) for j in range(5)),
            'source coordinates reconstruct the integral descent matrix',
        )
        descent = fmpz_mat([[int(descent_q[i, j]) for j in range(5)] for i in range(n)])
        image_hnf = descent.hnf()
        index5 = math.prod(abs(int(image_hnf[i, i])) for i in range(5))
        weighted_descent = fmpz_mat(
            [[descent[i, j] * (wmax // wt[i]) ** 2 for j in range(5)] for i in range(n)]
        )
        gram5 = descent.transpose() * weighted_descent
        determinant_by_indices = fmpq(gram5.det(), G.det() * index5**2) * wmax**110
        require(
            Q.det() == determinant_by_indices,
            'quotient Gram determinant equals the independent covolume/index formula',
        )
    if construction_only:
        return dict(
            h=h,
            a=a,
            m=m,
            D=D,
            k=k,
            n=n,
            X=X,
            wt=wt,
            wmax=wmax,
            G=G,
            Q=Q,
            R=R,
            Z=Z,
            M=M,
            B=B,
            DA=DA,
            DB=DB,
            ET=ET,
            EL=EL,
            AC=AC,
            ss=ss,
            fs=fs,
            den=den,
        )
    qden = math.lcm(*(int(Q[i, j].q) for i in range(55) for j in range(55)))
    QI = fmpz_mat([[int(Q[i, j] * qden) for j in range(55)] for i in range(55)])
    g = math.gcd(*(int(QI[i, j]) for i in range(55) for j in range(55)))
    QI = fmpz_mat([[int(QI[i, j]) // g for j in range(55)] for i in range(55)])
    print(
        json.dumps(
            dict(
                stage='gram_lll',
                h=h,
                den_bits=qden.bit_length(),
                coefficient_bits=max(abs(int(x)).bit_length() for x in QI.entries()),
                seconds=round(time.monotonic() - start, 3),
            )
        ),
        flush=True,
    )
    if certificate:
        from util.asymmetric_kernel import run as kernel_run

        kr, total = kernel_run(h, a, True)
        kk = m + h + 1
        rawv = 26 * (kk * (kk - 1) // 2 - 2 * h * kk) + 275 * (kk - 2 * h) - 200
        vv = [(rawv + 20 * ((expected(h, m, d)[4] + 19) // 20)) // 20 for d in ds]
    QL = QI
    require(passes >= 1, 'at least one exact-metric reduction pass')
    for iteration in range(passes):
        bits = max(abs(int(x)).bit_length() for x in QL.entries())
        shift = max(0, bits - 512)
        half = 1 << shift - 1 if shift else 0
        approx = fmpz_mat(
            [
                [
                    (int(QL[i, j]) + half) // (1 << shift)
                    + (55 if shift and i == j else 0)
                    for j in range(55)
                ]
                for i in range(55)
            ]
        )
        reduced, U = approx.lll(transform=True, rep='gram', gram='approx')
        require(
            U * approx * U.transpose() == reduced and abs(int(U.det())) == 1,
            'Exact obligation: U * approx * U.transpose() == reduced and abs(int(U.det())) == 1',
        )
        QL = U * QL * U.transpose()
        ll = [0.5 * (log2int(QL[i, i]) + log2int(g) - log2int(qden)) for i in range(55)]
        print(
            json.dumps(
                dict(
                    stage='rounded_metric_pass',
                    h=h,
                    iteration=iteration,
                    loglength=[round(min(ll), 5), round(max(ll), 5)],
                    seconds=round(time.monotonic() - start, 3),
                )
            ),
            flush=True,
        )
        if certificate:
            maxsq = max(fmpq(QL[i, i]) * g / qden for i in range(55))
            qbound = math.isqrt(int(maxsq.p) // int(maxsq.q))
            if qbound * qbound * int(maxsq.q) < int(maxsq.p):
                qbound += 1
            candidate_bound = qbound + (total + 1) // 2
            candidate_height = (800 * k * (1 << min(X)) * candidate_bound).bit_length()
            if min(vv) > candidate_height:
                break
    rels = []
    for i, gam in enumerate(relations):
        cc, _ = primitive([c / ss[i + j] for j, c in enumerate(gam)])
        for e in range(20):
            row = [0] * n
            for j, c in enumerate(cc):
                for f, x in enumerate(coords(mul(monomial(e), c))):
                    row[20 * (i + j) + f] = int(x)
            require(
                fmpz_mat([row]) * M == fmpz_mat(1, 60),
                'Exact obligation: fmpz_mat([row]) * M == fmpz_mat(1, 60)',
            )
            rels.append(row)
    K = fmpz_mat(rels)
    require(K.rank() == n - 60, 'Exact obligation: K.rank() == n - 60')
    cover_sum = sum(max((abs(x) * w for x, w in zip(row, wt))) for row in rels)
    cover_log = log2int(cover_sum) + 0.5 * math.log2(n) - 1
    answer = dict(
        h=h,
        m=m,
        D=D,
        a=a,
        quotient_rank=55,
        quotient_reduced_loglength=[round(min(ll), 5), round(max(ll), 5)],
        explicit_kernel_cover_logupper=round(cover_log, 5),
        seconds=round(time.monotonic() - start, 3),
    )
    if certificate:
        maxsq = max(fmpq(QL[i, i]) * g / qden for i in range(55))
        qbound = math.isqrt(int(maxsq.p) // int(maxsq.q))
        if qbound * qbound * int(maxsq.q) < int(maxsq.p):
            qbound += 1
        require(
            qbound * qbound * int(maxsq.q) >= int(maxsq.p),
            'Exact obligation: qbound * qbound * int(maxsq.q) >= int(maxsq.p)',
        )
        input_bound = qbound + (total + 1) // 2
        output_bound = 800 * k * (1 << min(X)) * input_bound
        answer.update(
            kernel_cover_logupper=kr['kernel_cover_logupper'],
            input_bound_bits=input_bound.bit_length(),
            minimum_value=min(vv),
            complete_height_bound=output_bound.bit_length(),
            certified_margin=min(vv) - output_bound.bit_length(),
            seconds=round(time.monotonic() - start, 3),
        )
    return answer
