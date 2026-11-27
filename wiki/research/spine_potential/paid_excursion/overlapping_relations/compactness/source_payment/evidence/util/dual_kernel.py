"""Exact full-source quotient via the complete small-dimensional integer kernel."""

from fractions import Fraction as F
from math import gcd, lcm, log2
from itertools import combinations
from flint import fmpz_mat, fmpq_mat
import time, sys
from source_geometry import data, need

sys.set_int_max_str_digits(0)


def logq(q):
    return log2(q.numerator) - log2(q.denominator)


def fast(m, h, K, full=True):
    start = time.monotonic()
    n = K + 1
    X, O, lam, gamma, hs, dip = data(m, h + K)
    bs = [int(hs[j] * 3 ** O[j + 1] / 16**j) for j in range(h + K)]
    rows = []
    for i in range(h):
        row = [bs[i + j] * 3 ** (O[i + K + 1] + O[j] - O[i + j + 1]) for j in range(n)]
        g = gcd(*row)
        rows.append([t // g if g else t for t in row])
    A = fmpz_mat(rows)
    raw, r = A.nullspace()
    need(r == n - h, 'full rank bank')
    B = [[int(raw[j, k]) for k in range(r)] for j in range(n)]
    contents = []
    for k in range(r):
        g = gcd(*(B[j][k] for j in range(n)))
        contents.append(g)
        for j in range(n):
            B[j][k] //= g
    metric = [lam[j] ** 2 * (j + 1) ** 2 for j in range(n)]
    C = [
        [sum((metric[j] * B[j][k] * B[j][l] for j in range(n)), F(0)) for l in range(r)]
        for k in range(r)
    ]
    s = [sum(B[j][k] * X[j] for j in range(n)) for k in range(r)]
    CC = fmpq_mat([[str(t) for t in row] for row in C])
    tt = CC.solve(fmpq_mat(r, 1, s))
    t = [F(str(tt[k, 0])) for k in range(r)]
    d = sum((a * b for a, b in zip(s, t)), F(0))
    need(d > 0, 'source feasible')
    E = 1 / d
    cq = [sum((B[j][k] * t[k] for k in range(r)), F(0)) for j in range(n)]
    den = lcm(*(v.denominator for v in cq))
    rawc = [int(v * den) for v in cq]
    content = gcd(*rawc)
    c = [v // content for v in rawc]
    S = sum(c[j] * X[j] for j in range(n))
    need(S and S % 16**h == 0, 'actual primitive original source pays height')
    need(
        all(sum(row[j] * c[j] for j in range(n)) == 0 for row in rows),
        'all carry rows paid',
    )
    need(
        sum((metric[j] * c[j] * c[j] for j in range(n)), F(0)) / S**2 == E,
        'complete kernel optimum',
    )
    out = dict(
        m=str(m),
        h=h,
        K=K,
        terminal=4 * (h + K),
        live=dip is None,
        first_dip=dip,
        rank=h,
        kernel_dimension=r,
        energy=str(E),
        reserve=str(d),
        log2_energy=logq(E),
        states=[str(v) for v in X],
        odd_counts=O,
        kernel_basis=[[str(v) for v in row] for row in B],
        kernel_column_contents=[str(v) for v in contents],
        integer_vector=[str(v) for v in c],
        primitive_content=str(content),
        actual_source=str(S),
        source_quotient=str(S // 16**h),
    )
    if full:
        need(r == 2, 'full minor computation currently dimension two')
        W = [[0] * n for _ in range(n)]
        gW = 0
        for j, k in combinations(range(n), 2):
            v = B[j][0] * B[k][1] - B[j][1] * B[k][0]
            W[j][k] = v
            W[k][j] = -v
            gW = gcd(gW, v)
        W = [[v // gW for v in row] for row in W]
        D = F(str(CC.det())) / gW**2
        N = d * D
        M = F(0)
        NN = F(0)
        DD = F(0)
        image = 0
        subs = []
        for j, k in combinations(range(n), 2):
            DD += W[j][k] ** 2 * metric[j] * metric[k]
        need(DD == D, 'complete weighted denominator via dual minors')
        for j in range(n):
            g = gcd(*W[j])
            need(g > 0, 'all restricted subsets full rank')
            src = sum(W[j][k] * X[k] for k in range(n))
            need(src % g == 0, 'primitive original subset source')
            image = gcd(image, src)
            NN += src * src * metric[j]
            if src:
                M += g * g * metric[j]
            subs.append(
                dict(
                    omitted_column=j,
                    relative_cofactor_content=str(g),
                    actual_source=str(src // g),
                )
            )
        need(NN == N, 'complete weighted numerator via actual dual sources')
        need(image % 16**h == 0, 'full source image paid')
        for z in subs:
            s0 = int(z['actual_source'])
            need(s0 % image == 0, 'every primitive source has actual image quotient')
            z['source_quotient'] = str(s0 // image)
        Q = N / (image**2 * M)
        R = D / (image**2 * M)
        need(Q >= 1 and R / Q == E, 'full weighted source quotient')
        out.update(
            dual_wedge_content=str(gW),
            image=str(image),
            image_quotient=str(image // 16**h),
            R=str(R),
            Q=str(Q),
            log2_R=logq(R),
            log2_Q=logq(Q),
            subsets=subs,
        )
    out['seconds'] = time.monotonic() - start
    return out
