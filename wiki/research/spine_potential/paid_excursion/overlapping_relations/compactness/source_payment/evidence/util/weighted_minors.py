"""Complete exact source mass past a periodic-prefix defect, using integer Gram determinants."""

from fractions import Fraction as F
from math import gcd, lcm, prod, log2
from itertools import combinations
import sys, time
from flint import fmpz_mat, fmpq_mat
from source_geometry import data, need

sys.set_int_max_str_digits(0)


def detdiv(A, r):
    S = A.snf()
    return prod(int(S[i, i]) for i in range(r))


def logq(q):
    return log2(q.numerator) - log2(q.denominator)


def complete(m, h, K, full=True, a=3):
    started = time.monotonic()
    X, O, lam, gamma, hs, dip = data(m, h + K, a, 1)
    bs = [int(hs[n] * a ** O[n + 1] / 16**n) for n in range(h + K)]
    rows = []
    for i in range(h):
        row = [
            bs[i + j] * a ** (O[i + K + 1] + O[j] - O[i + j + 1]) for j in range(K + 1)
        ]
        g = gcd(*row)
        rows.append([v // g if g else v for v in row])
    A = fmpz_mat(rows)
    z = [F(1, (j + 1) ** 2) / lam[j] ** 2 for j in range(K + 1)]
    den = lcm(*(t.denominator for t in z))
    zi = [int(t * den) for t in z]
    AZ = fmpz_mat([[rows[i][j] * zi[j] for j in range(K + 1)] for i in range(h)])
    G = AZ * A.transpose()
    detG = int(G.det())
    need(detG > 0, 'full row rank at selected defect bank')
    C = fmpz_mat([X[: K + 1]] + rows)
    CZ = fmpz_mat([[int(C[i, j]) * zi[j] for j in range(K + 1)] for i in range(h + 1)])
    detN = int((CZ * C.transpose()).det())
    need(detN > 0, 'source feasible at selected bank')
    D = F(detG, den**h)
    N = F(detN, den ** (h + 1))
    d = N / D
    E = 1 / d
    # Full optimum, with a primitive actual original source after clearing.
    rhs = AZ * fmpz_mat(K + 1, 1, X[: K + 1])
    sol = fmpq_mat(G).solve(fmpq_mat(rhs))
    cb = []
    for j in range(K + 1):
        v = F(X[j]) - sum((F(str(sol[i, 0])) * rows[i][j] for i in range(h)), F(0))
        cb.append(v * zi[j])
    cden = lcm(*(v.denominator for v in cb))
    raw = [int(v * cden) for v in cb]
    content = gcd(*raw)
    c = [v // content for v in raw]
    S = sum(c[j] * X[j] for j in range(K + 1))
    need(S != 0 and S % 16**h == 0, 'full optimum pays original binary source')
    need(
        all(sum(row[j] * c[j] for j in range(K + 1)) == 0 for row in rows),
        'all original carry rows',
    )
    need(
        sum((F(c[j] * c[j]) / z[j] for j in range(K + 1)), F(0)) / S**2 == E,
        'full primitive norm equals optimum',
    )
    out = dict(
        m=str(m),
        multiplier=a,
        h=h,
        K=K,
        terminal=4 * (h + K),
        live=dip is None,
        first_dip=dip,
        rank=h,
        energy=str(E),
        log2_energy=logq(E),
        reserve=str(d),
        integer_vector=[str(v) for v in c],
        primitive_content=str(content),
        actual_source=str(S),
        source_quotient=str(S // 16**h),
        source_v2=(abs(S) & -abs(S)).bit_length() - 1,
        states=[str(v) for v in X],
        odd_counts=O,
        carry_rows=[[str(v) for v in row] for row in rows],
        D=str(D),
        N=str(N),
    )
    if full:
        gc = abs(detdiv(A, h))
        gs = abs(detdiv(C, h + 1))
        need(gs % gc == 0, 'full image ratio')
        nu = gs // gc
        need(nu % 16**h == 0, 'source image pays endpoint')
        M = F(0)
        NN = F(0)
        mass = F(0)
        subs = []
        for J in combinations(range(K + 1), h + 1):
            AJ = fmpz_mat([[rows[i][j] for j in J] for i in range(h)])
            basis, nullity = AJ.nullspace()
            if nullity != 1:
                continue
            vv = [int(basis[k, 0]) for k in range(h + 1)]
            g = gcd(*vv)
            v = [t // g for t in vv]
            pivot = next(k for k, t in enumerate(v) if t)
            minor = fmpz_mat(
                [[rows[i][j] for k, j in enumerate(J) if k != pivot] for i in range(h)]
            )
            dd = int(minor.det())
            need(dd % v[pivot] == 0, 'full cofactor content')
            tt = abs(dd // v[pivot])
            source = sum(v[k] * X[j] for k, j in enumerate(J))
            zz = prod(z[j] for j in J)
            NN += tt * tt * source * source * zz
            mass += (
                tt
                * tt
                * zz
                * sum((F(v[k] * v[k]) / z[j] for k, j in enumerate(J)), F(0))
            )
            if source:
                need(source % nu == 0, 'every actual quotient belongs to full image')
                M += tt * tt * zz
            subs.append(
                dict(
                    J=list(J),
                    content=str(tt),
                    primitive_vector=[str(t) for t in v],
                    source=str(source),
                    quotient=str(source // nu),
                )
            )
        need(NN == N, 'all source minors reconstruct full numerator')
        need(mass == (K + 1 - h) * D, 'all overlaps reconstruct full denominator')
        Q = N / (nu**2 * M)
        R = D / (nu**2 * M)
        need(R / Q == E and Q >= 1, 'full weighted source quotient')
        out.update(
            image=str(nu),
            image_quotient=str(nu // 16**h),
            R=str(R),
            Q=str(Q),
            log2_R=logq(R),
            log2_Q=logq(Q),
            subsets=subs,
        )
    out['seconds'] = time.monotonic() - started
    return out
