"""Original-pd odd-next selectors with complete period and source evaluation.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

from itertools import combinations
from math import gcd, log2

from flint import fmpz_mat
from util.dyadic_filtration import need
from util.literal_banks import int_kernel, primitive_report, v2
from util.source_circuits import circuit_data


def test(ob, b, n, m, h):
    times = list(range(b, b + n))
    need(all(t in ob.pd for t in times), 'every selected start is original global pd')
    need(
        all(0 <= ob.ell[t + s] - h <= ob.O[t + s] for t in times for s in range(m + 2)),
        'all refined columns available at the same fixed seed',
    )
    k = [o - a for o, a in zip(ob.O, ob.ell)]
    omega = [max(k[t + s] - k[t] for t in times) for s in range(m + 2)]
    rows = [
        [3 ** (omega[s] - k[t + s] + k[t]) * ob.column(t, h, s)[2] for t in times]
        for s in range(m + 2)
    ]
    delta = [
        [
            2 * rows[s + 1][i] - 3 ** (omega[s + 1] - omega[s]) * rows[s][i]
            for i in range(n)
        ]
        for s in range(m + 1)
    ]
    K = int_kernel([[1] * n] + delta[:m], n)
    nxt = [sum(g * d for g, d in zip(gamma, delta[m])) for gamma in K]
    d = gcd(*nxt)
    T = times[-1]
    source = [3 ** (k[t] - k[b]) * 2 ** (T - t) for t in times]
    C = circuit_data(source, exact_index=True)['circuits']
    projected = [[sum(g * d for g, d in zip(c, row)) for c in C] for row in delta]
    Z = int_kernel(projected[:m], len(C))
    nz = [sum(a * d for a, d in zip(z, projected[m])) for z in Z]
    source_zero_next_gcd = gcd(*nz)
    rec = dict(
        x0=str(ob.z0 - 1),
        starts=times,
        m=m,
        refinement=h,
        next_defect_gcd=str(d),
        source_zero_next_gcd=str(source_zero_next_gcd),
        source_circuit_index='1',
        preconditioned_maximum_entry=max(abs(a) for r in projected for a in r),
        source_zero_period_values=[
            str(sum(g * u for g, u in zip(c, rows[0]))) for c in C
        ],
    )
    if source_zero_next_gcd % 2:
        zz = next(z for z, v in zip(Z, nz) if v % 2)
        gg = [sum(a * c[i] for a, c in zip(zz, C)) for i in range(n)]
        AA, BB, NN = ob.pair(times, [h] * n, gg, 0, T)
        need(
            AA == 0 and NN != 0 and v2(NN) == m,
            'source-zero odd selector has the same period precision',
        )
        report = primitive_report(AA, BB, NN, ob.z0, T)
        need(
            report['precision'] == 0 and report['surplus'] == 0,
            'whole source-zero image loses every precision bit',
        )
        report.update(period_value=str(NN), period_v2=v2(NN), gamma=list(map(str, gg)))
        rec['source_zero_control'] = report
    if not d % 2:
        rec['result'] = 'no odd-next vector in this exact bank'
        return rec
    R = fmpz_mat(K).lll()
    candidates = [[int(R[i, j]) for j in range(n)] for i in range(R.nrows())]
    for a, b0 in combinations(candidates[:], 2):
        for sign in (-1, 1):
            candidates.append([x + sign * y for x, y in zip(a, b0)])
    best = None
    best_norm = None
    for gamma in candidates:
        if not sum(g * d for g, d in zip(gamma, delta[m])) % 2:
            continue
        need(
            sum(gamma) == 0
            and all(sum(g * d for g, d in zip(gamma, r)) == 0 for r in delta[:m]),
            'actual odd-next selector constraints',
        )
        N = sum(g * u for g, u in zip(gamma, rows[0]))
        need(N != 0 and v2(N) == m, 'original period has exact selected valuation')
        A, B, NN = ob.pair(times, [h] * n, gamma, 0, T)
        need(NN == N, 'same original period in both complete coefficients')
        rep = primitive_report(A, B, N, ob.z0, T)
        triangle = 0
        for i, g in enumerate(gamma):
            AA, BB, _ = ob.pair(times, [h] * n, [int(i == j) for j in range(n)], 0, T)
            triangle += abs(g) * (abs(AA) + abs(BB))
        odd_g = gcd(A, B) // 2 ** v2(gcd(A, B))
        rep.update(
            gamma=list(map(str, gamma)),
            period_value=str(N),
            period_v2=v2(N),
            source_zero=(A == 0),
            coefficient_l1_bits=log2(sum(map(abs, gamma))),
            triangle_surplus=T + m + log2(odd_g) - log2(triangle),
            full_content=str(gcd(A, B)),
        )
        if best is None or rep['surplus'] > best['surplus']:
            best = rep
        if (
            best_norm is None
            or rep['coefficient_l1_bits'] < best_norm['coefficient_l1_bits']
        ):
            best_norm = rep
    need(
        best is not None, 'odd gcd gives an odd basis vector after unimodular reduction'
    )
    rec.update(
        result='odd-next class attained',
        best_attained=best,
        least_norm_attained=best_norm,
    )
    return rec
