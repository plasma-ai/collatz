"""First test of finite-theta shear generators, with complete primitive prices."""

from __future__ import annotations

import json
import math
import time

from flint import fmpq_mat, fmpq_poly, fmpz_mat

from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    expected,
    monomial,
    mul,
    power,
    project,
    require,
    v20,
    vp_field,
)
from util.covolume_dual import build, logq


def emit(**kw):
    print(json.dumps(kw), flush=True)


def choose(rows):
    prime = (1 << 61) - 1
    basis = {}
    chosen = []
    for cost, N, j, v in sorted(rows, key=lambda r: r[0]):
        x = [a % prime for a in v]
        for piv, b in sorted(basis.items()):
            c = x[piv]
            if c:
                x = [(xx - c * bb) % prime for xx, bb in zip(x, b)]
        piv = next((i for i, a in enumerate(x) if a), None)
        if piv is not None:
            iv = pow(x[piv], -1, prime)
            basis[piv] = [(a * iv) % prime for a in x]
            chosen.append((cost, N, j))
            if len(chosen) == 55:
                break
    return chosen


def main(h, a):
    start = time.monotonic()
    d = build(h, a)
    ids = [i for i in range(60) if all(d['EL'][i, j] == 0 for j in range(60, 65))]
    ins = fmpq_mat([[int(j == ids[i]) for i in range(55)] for j in range(60)])
    ext = fmpq_mat(d['ET']).inv() * ins
    phys = d['L'].inv() * ext
    ex = [3, 8, 11, 15, 16]
    de = fmpz_mat(
        [
            [
                int(
                    project(mul(monomial(i), monomial(e)))
                    - project(monomial(e)) * project(monomial(i))
                )
                for e in ex
            ]
            for i in range(20)
        ]
    )
    H, T = de.hnf(transform=True)
    K = fmpz_mat([[T[i, j] for j in range(20)] for i in range(5, 20)]).lll()
    require(K * de == fmpz_mat(15, 5), 'fixed first-source descent basis')
    As = [fmpq_poly([K[i, j] for j in range(20)]) for i in range(15)]
    q = monomial(26, a)
    zs = [monomial(295, a**11), monomial(275, a**10)]
    th = [ZERO, ZERO]
    terms = [ONE, ONE]
    rows = []
    Q = d['Q']
    RL = fmpq_mat(d['R']) * d['L']
    L = d['m'] - 2 * h
    K0 = L * (L + 21) // 2 + 10
    kk = d['m'] + h + 1
    n = (
        min(
            20 * ((expected(h, d['m'], delta)[4] + 19) // 20)
            + 26 * (kk * (kk - 1) // 2 - 2 * h * kk)
            + b * (kk - 2 * h)
            for delta in range(-d['D'], d['D'] + 2)
            for b in [295, 275]
        )
        // 20
    )
    local_checks = 0
    for N in range(6 * h + 21):
        U = fmpq_mat(
            [
                [c for z in [A, mul(A, th[0]), mul(A, th[1])] for c in coords(z)]
                for A in As
            ]
        )
        F = U * phys
        scal = []
        ints = []
        for j in range(15):
            den = math.lcm(*(int(F[j, e].q) for e in range(55)))
            v = [int(F[j, e] * den) for e in range(55)]
            g = math.gcd(*v)
            require(g != 0, 'nonzero sheared primal source')
            ints.append([x // g for x in v])
            scal.append((den, g))
        I = fmpz_mat(ints)
        actual = fmpq_mat(I) * RL
        for j, (den, g) in enumerate(scal):
            require(
                all(actual[j, e] * g == U[j, e] * den for e in range(60)),
                'primitive shear row is an actual integral source class',
            )
            AA = fmpq_poly([actual[j, e] for e in range(20)])
            u20 = max(0, 20 * n - 26 * (N * (N - 1) // 2) - 275 * N)
            aval = max(K0, (N - 1) * (N + 20) // 2 if N else 0)
            require(
                all(x.q == 1 for x in actual.entries()),
                'all actual source coordinates are integral',
            )
            require(
                v20(AA) >= u20 and vp_field(AA, a) >= aval,
                'exact dyadic and multiplier divisibility of every Taylor-line source',
            )
            local_checks += 1
        gram = fmpq_mat(I) * Q * fmpq_mat(I.transpose())
        costs = [logq(gram[j, j]) / 2 for j in range(15)]
        for j, cost in enumerate(costs):
            rows.append((cost, N, j, ints[j]))
        emit(
            stage='shear',
            h=h,
            a=a,
            N=N,
            min_loglength=min(costs),
            max_loglength=max(costs),
            seconds=time.monotonic() - start,
        )
        for s in range(2):
            th[s] += terms[s]
            terms[s] = mul(terms[s], mul(power(q, N), zs[s]))
    first = choose([r for r in rows if r[1] <= 20])
    require(len(first) == 55, 'twenty-one consecutive shears jointly have rank55')
    chosen = choose(rows)
    require(len(chosen) == 55, 'finite shear spanning certificate')
    require(
        local_checks == 15 * (6 * h + 21),
        'complete retained Taylor divisibility domain',
    )
    emit(
        stage='shear_result',
        h=h,
        a=a,
        rank=len(chosen),
        best_row=min(r[0] for r in rows),
        best_rank55_max=chosen[-1][0],
        selected_cutoffs=sorted(set(r[1] for r in chosen)),
        Q55_leading_budget=8 * h * h / 15,
        local_divisibility_checks=local_checks,
        seconds=time.monotonic() - start,
    )
