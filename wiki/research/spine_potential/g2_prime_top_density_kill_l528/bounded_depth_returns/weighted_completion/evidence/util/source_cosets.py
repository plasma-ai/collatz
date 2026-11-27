"""Exact primal-dual coset norms and full-source lattice rounding.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations, product
from math import floor, gcd, log2

from flint import fmpq_mat, fmpz_mat
from util.dyadic_filtration import need
from util.literal_banks import int_kernel, primitive_report, v2
from util.projective_charge import form_product, free, logq


def rat(a):
    return Q(str(a))


def independent(rows):
    chosen = []
    rk = 0
    for row in rows:
        new = fmpz_mat(chosen + [row]).rank()
        if new > rk:
            chosen.append(row)
            rk = new
    return chosen


def l1_optimum(M, b):
    q, n = len(M), len(M[0])
    best = None
    examined = 0
    full_rank = 0
    for inds in combinations(range(n), q):
        examined += 1
        Z = fmpq_mat([[r[i] for i in inds] for r in M])
        if not Z.det():
            continue
        full_rank += 1
        xx = Z.solve(fmpq_mat([[v] for v in b]))
        x = [Q(0)] * n
        for j, i in enumerate(inds):
            x[i] = rat(xx[j, 0])
        cost = sum(map(abs, x))
        if best is not None and cost >= best[0]:
            continue
        best = (cost, x, inds)
    need(best is not None, 'nonempty unit real fiber')
    cost, x, inds = best
    for j, r in enumerate(M):
        need(
            sum(a * c for a, c in zip(x, r)) == b[j], 'exact real optimizer constraints'
        )
    zero = [j for j, i in enumerate(inds) if not x[i]]
    dual = None
    Z = fmpq_mat([[r[i] for i in inds] for r in M])
    for signs in product((-1, 1), repeat=len(zero)):
        sg = [1 if x[i] > 0 else -1 for i in inds]
        for j, s in zip(zero, signs):
            sg[j] = s
        yy = Z.transpose().solve(fmpq_mat([[s] for s in sg]))
        y = [rat(yy[j, 0]) for j in range(q)]
        if all(abs(sum(y[j] * M[j][i] for j in range(q))) <= 1 for i in range(n)):
            need(sum(y[j] * b[j] for j in range(q)) == cost, 'exact dual equality')
            dual = y
            break
    need(dual is not None, 'attained optimizer has an exact feasible dual')
    return (
        cost,
        x,
        dict(
            support=list(inds),
            values=list(map(str, x)),
            dual=list(map(str, dual)),
            optimum=str(cost),
            bases_examined=examined,
            full_rank_bases=full_rank,
        ),
    )


def check(ob, meta):
    starts, hh, m = (meta['starts'], meta['refinements'], meta['m'])
    n = len(starts)
    T = max(starts) + m
    rows = [[ob.column(t, h, s)[2] for t, h in zip(starts, hh)] for s in range(m + 1)]
    p = meta['modified_profile']
    inn = [
        [2 * rows[s + 1][i] - 3 ** (p[s + 1] - p[s]) * rows[s][i] for i in range(n)]
        for s in range(m)
    ]
    R = [[1] * n] + rows[:-1]
    K = int_kernel(R, n)
    Rs = independent([[1] * n, rows[0]] + inn[:-1])
    M = Rs + [inn[-1]]
    need(fmpz_mat(M).rank() == len(M), 'independent terminal carry')
    tau, x, opt = l1_optimum(M, [0] * len(Rs) + [2])
    width = max(inn[-1]) - min(inn[-1])
    need(tau >= Q(4, width), 'carry lower bound on the exact quotient norm')
    image = [list(reversed(ob.pair(starts, hh, g, m, T)[::2])) for g in K]
    H, U = fmpz_mat(image).hnf(transform=True)
    need(H.rank() == 2, 'rank-two complete source-value image')
    d, a0, a1 = (int(H[0, 0]), int(H[0, 1]), int(H[1, 1]))
    need(d > 0 and a1 > 0 and (int(H[1, 0]) == 0), 'positive triangular image')
    lifts = [
        [sum(int(U[i, k]) * K[k][j] for k in range(len(K))) for j in range(n)]
        for i in range(2)
    ]
    need(ob.pair(starts, hh, lifts[0], m, T)[::2] == (a0, d), 'first complete lift')
    need(
        ob.pair(starts, hh, lifts[1], m, T)[::2] == (a1, 0), 'zero-value complete lift'
    )
    Z = int_kernel(R + [rows[-1]], n)
    Zm = fmpz_mat(Z).lll()
    Z = [[int(Zm[i, j]) for j in range(n)] for i in range(Zm.nrows())]
    rr, rk = fmpq_mat(Z).rref()
    piv = [next(j for j in range(n) if rr[i, j]) for i in range(rk)]
    base = lifts[0]
    diff = [d * x[i] - base[i] for i in range(n)]
    zz = fmpq_mat([[row[i] for i in piv] for row in Z]).transpose()
    eta0 = zz.solve(fmpq_mat([[str(diff[i])] for i in piv]))
    eta = [rat(eta0[j, 0]) for j in range(len(Z))]
    need(
        all(sum(eta[j] * Z[j][i] for j in range(len(Z))) == diff[i] for i in range(n)),
        'real optimizer lies in the same exact affine value fiber',
    )
    C = Q(sum(sum(map(abs, row)) for row in Z), 2)
    out = dict(
        starts=starts,
        refinements=hh,
        m=m,
        T=T,
        coefficient_norm=opt,
        rounding_constant=str(C),
        rounding_constant_bits=log2(C),
        image_d=str(d),
        source_offset=str(a0),
        source_step=str(a1),
        image_relative_dyadic_index=v2(d * a1),
        cases=[],
    )
    for L in (0, 16, 32, 64, 128, 256):
        k = 2 ** max(0, L - v2(d))
        N = d * k
        rounded = [floor(k * a + Q(1, 2)) for a in eta]
        gamma = [
            k * base[i] + sum(rounded[j] * Z[j][i] for j in range(len(Z)))
            for i in range(n)
        ]
        A, B, NN = ob.pair(starts, hh, gamma, m, T)
        need(
            NN == N and all(sum((a * c for a, c in zip(gamma, r))) == 0 for r in R),
            'rounded exact nonzero coset',
        )
        G = sum(map(abs, gamma))
        need(
            N * tau <= G <= N * tau + C,
            'uniform additive-error quotient norm approximation',
        )
        target = Q(2**T * N, ob.z0)
        q0 = floor((target - k * a0) / a1)
        opts = []
        for q in range(q0 - 1, q0 + 3):
            gg = [k * lifts[0][i] + q * lifts[1][i] for i in range(n)]
            AA, BB, NNN = ob.pair(starts, hh, gg, m, T)
            need(NNN == N, 'whole-fiber source tuning')
            if AA:
                opts.append((abs(AA) + abs(BB), gg, AA, BB))
        raw, gg, AA, BB = min(opts, key=lambda a: a[0])
        tuned = primitive_report(AA, BB, N, ob.z0, T)
        tuned.update(
            coefficient_l1_bits=log2(sum(map(abs, gg))),
            full_content=str(gcd(AA, BB)),
            raw_height=str(raw),
        )
        rounded_report = primitive_report(A, B, N, ob.z0, T)
        rounded_report.update(
            coefficient_l1_bits=log2(G),
            relative_norm_gap=str(Q(G, N * tau) - 1),
            source_zero=A == 0,
        )
        out['cases'].append(
            dict(
                L=L,
                N=str(N),
                rounded_norm=rounded_report,
                whole_fiber_height_optimum=tuned,
            )
        )
    return out


def source_aware(ob, meta):
    starts, hh, m = (meta['starts'], meta['refinements'], meta['m'])
    n = len(starts)
    T = max(starts) + m
    rows = [[ob.column(t, h, s)[2] for t, h in zip(starts, hh)] for s in range(m + 1)]
    p = meta['modified_profile']
    inn = [
        [2 * rows[s + 1][i] - 3 ** (p[s + 1] - p[s]) * rows[s][i] for i in range(n)]
        for s in range(m)
    ]
    R = [[1] * n] + rows[:-1]
    Rs = independent([[1] * n, rows[0]] + inn[:-1])
    columns = [
        ob.pair(starts, hh, [int(i == j) for j in range(n)], m, T) for i in range(n)
    ]
    sources = [c[0] for c in columns]
    constants = [c[1] for c in columns]
    M = Rs + [inn[-1], constants]
    need(fmpz_mat(M).rank() == len(M), 'critical pair constraint is independent')
    target = [0] * len(Rs) + [2, 0]
    tau, x, opt = l1_optimum(M, target)
    inds = opt['support']
    MS = fmpq_mat([[r[i] for i in inds] for r in M])
    xB0 = MS.solve(fmpq_mat([[int(j == len(M) - 1)] for j in range(len(M))]))
    xB = [Q(0)] * n
    for j, i in enumerate(inds):
        xB[i] = rat(xB0[j, 0])
    K = int_kernel(R, n)
    image = [list(reversed(ob.pair(starts, hh, g, m, T)[::2])) for g in K]
    H, U = fmpz_mat(image).hnf(transform=True)
    d, a0, a1 = (int(H[0, 0]), int(H[0, 1]), int(H[1, 1]))
    need(d == 1, 'unit target for primitive whole-fiber optimization')
    lifts = [
        [sum(int(U[i, k]) * K[k][j] for k in range(len(K))) for j in range(n)]
        for i in range(2)
    ]
    Z = int_kernel(R + [rows[-1], sources], n)
    Zm = fmpz_mat(Z).lll()
    Z = [[int(Zm[i, j]) for j in range(n)] for i in range(Zm.nrows())]
    rr, rk = fmpq_mat(Z).rref()
    piv = [next(j for j in range(n) if rr[i, j]) for i in range(rk)]
    Zsquare = fmpq_mat([[row[i] for i in piv] for row in Z]).transpose()
    Ckernel = Q(sum(sum(map(abs, row)) for row in Z), 2)
    Csource = ob.z0 * a1 * sum(map(abs, xB))
    out = dict(
        starts=starts,
        m=m,
        T=T,
        critical_norm=opt,
        kernel_rounding_constant=str(Ckernel),
        kernel_rounding_constant_bits=log2(Ckernel),
        source_rounding_constant=str(Csource),
        source_rounding_constant_bits=log2(Csource),
        cases=[],
    )
    dual = list(map(Q, opt['dual']))
    for L in (0, 32, 64, 128, 256, 512):
        N = 2**L
        q0 = floor((Q(2**T * N, ob.z0) - N * a0) / a1)
        pool = []
        for q in (q0, q0 + 1):
            gg = [N * lifts[0][i] + q * lifts[1][i] for i in range(n)]
            A, B, NN = ob.pair(starts, hh, gg, m, T)
            need(NN == N, 'whole source-aware fiber')
            if A:
                pool.append((abs(A) + abs(B), gg, A, B))
        _, base, A, B = min(pool, key=lambda a: a[0])
        need(abs(B) <= ob.z0 * a1, 'bounded whole-fiber constant remainder')
        real = [N * x[i] + B * xB[i] for i in range(n)]
        diff = [real[i] - base[i] for i in range(n)]
        eta0 = Zsquare.solve(fmpq_mat([[str(diff[i])] for i in piv]))
        eta = [rat(eta0[j, 0]) for j in range(len(Z))]
        need(
            all(
                sum(eta[j] * Z[j][i] for j in range(len(Z))) == diff[i]
                for i in range(n)
            ),
            'exact whole-pair zero-kernel correction',
        )
        rounded = [floor(a + Q(1, 2)) for a in eta]
        gamma = [
            base[i] + sum(rounded[j] * Z[j][i] for j in range(len(Z))) for i in range(n)
        ]
        AA, BB, NN = ob.pair(starts, hh, gamma, m, T)
        need((AA, BB, NN) == (A, B, N), 'rounding preserves both complete coefficients')
        need(
            all(sum((g * v for g, v in zip(gamma, r))) == 0 for r in R),
            'rounding retains every original period and zero row',
        )
        G = sum(map(abs, gamma))
        lower = N * tau + dual[-1] * B
        need(
            lower <= G <= N * tau + Csource + Ckernel,
            'two-sided source-aware norm certificate',
        )
        rep = primitive_report(A, B, N, ob.z0, T)
        need(ob.z0 * (abs(A) + abs(B)) > 2 ** (T + L), 'strict same-index seed ceiling')
        active = [(g, c) for g, c in zip(gamma, columns) if g]
        terms = [Q(g * c[0], 2 ** (T + L)) for g, c in active]
        fp = form_product([Q(1)] + terms, [1] + [-ob.z0] * len(terms), 3)
        need(Q(fp['total']) == Q(B, 2 ** (T + L)), 'complete critical error')
        exterior = 1
        for g, c in active:
            exterior *= free(g, 3)
        need(exterior == int(fp['exterior']), 'full projective outside-prime cost')
        rep.update(
            coefficient_l1_bits=log2(G),
            lower_norm_bound=str(lower),
            exact_norm=str(G),
            normalized_norm=str(Q(G, N)),
            full_content=str(gcd(A, B)),
            gamma=list(map(str, gamma)),
            source_error_bits=-logq(abs(Q(B, 2 ** (T + L)))),
            critical_height_bits=log2(int(fp['height'])),
            coefficient_exterior_bits=log2(exterior),
            aggregate_critical_margin_bits=-logq(abs(Q(B, 2 ** (T + L))))
            - log2(exterior),
            source_column_norm_bits=log2(
                sum((abs(g) * abs(c[0]) for g, c in zip(gamma, columns)))
            ),
        )
        out['cases'].append(dict(L=L, result=rep))
    return out
