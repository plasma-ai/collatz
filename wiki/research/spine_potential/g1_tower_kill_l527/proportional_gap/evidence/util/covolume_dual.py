"""Exact source-coordinate test of N2; no claim of cofinal behavior."""

from __future__ import annotations

import argparse
import json
import math
import time

from flint import fmpq_mat, fmpz_mat

from util.asymmetric_windows import coords, log2int, monomial, mul, require


def logq(x):
    return log2int(int(x.p)) - log2int(int(x.q)) if x else None


def build(h, a):
    from util.asymmetric_quotient import run as construct

    data = construct(h, a, construction_only=True)
    P = fmpq_mat(
        [
            [
                c
                for x in [
                    data['AC'][j][0],
                    data['ss'][j] * data['fs'][j][2][0],
                    data['ss'][j] * data['fs'][j][2][1],
                ]
                for c in coords(mul(monomial(e), x))
            ]
            for j in range(3)
            for e in range(20)
        ]
    )
    L = fmpq_mat(data['B']) * P / data['den']
    require(
        all((x.q == 1 for x in L.entries())),
        'Exact obligation: all((x.q == 1 for x in L.entries()))',
    )
    data['L'] = L
    return data


def reduce_gram(Q, passes=50):
    n = Q.nrows()
    den = math.lcm(*(int(x.q) for x in Q.entries()))
    I = fmpz_mat([[int(Q[i, j] * den) for j in range(n)] for i in range(n)])
    g = math.gcd(*(int(x) for x in I.entries()))
    require(
        all((int(x) % g == 0 for x in I.entries())),
        'Exact obligation: all((int(x) % g == 0 for x in I.entries()))',
    )
    I = fmpz_mat([[int(I[i, j]) // g for j in range(n)] for i in range(n)])
    T = fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])
    old = None
    stable = 0
    for iteration in range(passes):
        bits = max((abs(int(x)).bit_length() for x in I.entries()))
        shift = max(0, bits - 512)
        half = 1 << shift - 1 if shift else 0
        app = fmpz_mat(
            [
                [
                    (int(I[i, j]) + half) // (1 << shift)
                    + (n if shift and i == j else 0)
                    for j in range(n)
                ]
                for i in range(n)
            ]
        )
        reduced, U = app.lll(transform=True, rep='gram', gram='approx')
        require(
            U * app * U.transpose() == reduced and abs(int(U.det())) == 1,
            'Exact obligation: U * app * U.transpose() == reduced and abs(int(U.det())) == 1',
        )
        I = U * I * U.transpose()
        T = U * T
        lengths = [
            0.5 * (log2int(I[i, i]) + log2int(g) - log2int(den)) for i in range(n)
        ]
        new = (round(min(lengths), 7), round(max(lengths), 7))
        stable = stable + 1 if new == old else 0
        old = new
        if iteration % 5 == 0 or stable >= 2:
            print(
                json.dumps(
                    dict(stage='dual_reduction', iteration=iteration, loglength=new)
                ),
                flush=True,
            )
        if stable >= 2:
            break
    return (T, fmpq_mat(I) * g / den, lengths)


def run(h, a, passes):
    start = time.monotonic()
    d = build(h, a)
    Qinv = d['Q'].inv()
    T, red, lengths = reduce_gram(Qinv, passes)
    P = fmpq_mat(d['G']).inv() * d['wmax'] ** 2
    cmin = P * fmpq_mat(d['R'].transpose()) * Qinv * fmpq_mat(T.transpose())
    require(
        fmpq_mat(d['R']) * cmin == fmpq_mat(T.transpose()),
        "Exact obligation: fmpq_mat(d['R']) * cmin == fmpq_mat(T.transpose())",
    )
    phys = d['L'].inv() * cmin
    indices = [i for i in range(60) if all((d['EL'][i, j] == 0 for j in range(60, 65)))]
    extension = fmpz_mat([[int(j == indices[i]) for i in range(55)] for j in range(60)])
    ext = fmpq_mat(d['ET']).inv() * fmpq_mat(extension) * fmpq_mat(T.transpose())
    require(
        all((x.q == 1 for x in ext.entries())),
        'Exact obligation: all((x.q == 1 for x in ext.entries()))',
    )
    require(
        fmpq_mat(d['R']) * ext == fmpq_mat(T.transpose()),
        "Exact obligation: fmpq_mat(d['R']) * ext == fmpq_mat(T.transpose())",
    )
    physical_integral = d['L'].inv() * ext
    require(
        all(
            (
                phys[i, j] == physical_integral[i, j]
                for i in range(20, 60)
                for j in range(55)
            )
        ),
        'Exact obligation: all((phys[i, j] == physical_integral[i, j] for i in range(20, 60) for j in range(55)))',
    )
    for j in range(55):
        logs = []
        for part in range(3):
            tr = [phys[20 * part, j] / 20] + [
                phys[20 * part + e, j] / 40 for e in range(1, 20)
            ]
            logs.append(logq(max((abs(x) for x in tr))))
        print(
            json.dumps(
                dict(
                    stage='dual_components',
                    h=h,
                    a=a,
                    row=j,
                    dual_loglength=round(lengths[j], 6),
                    trace_coefficient_log=[
                        round(x, 6) if x is not None else None for x in logs
                    ],
                    B_zero=all((phys[i, j] == 0 for i in range(20, 60))),
                )
            ),
            flush=True,
        )
    require(
        all((any((phys[i, j] for i in range(20, 60))) for j in range(55))),
        'all 55 tested short dual vectors retain a B source component',
    )
    print(
        json.dumps(
            dict(stage='done', h=h, checked=55, seconds=time.monotonic() - start)
        ),
        flush=True,
    )


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--h', type=int, default=12)
    p.add_argument('--a', type=int, default=3)
    p.add_argument('--passes', type=int, default=50)
    args = p.parse_args()
    run(args.h, args.a, args.passes)
