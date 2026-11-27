"""First test of a fixed-degree moving-window null-lattice construction.

Replace the long constant row by pi(A X_m - C), where X_m has its
six exact source coordinates.  On the six rows of pi(A t^e)=0, this
leaves exactly the same null lattice.  Boundary normalization removes
all quadratic-in-m height from the seventh row.
"""

from __future__ import annotations

import math
import time

from flint import fmpq, fmpq_mat, fmpz_mat

from util.core import bank
from util.field_descent import ONE, monomial, mul, power, project
from util.weighted_source import PI, E, field_data


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integral(row):
    d = math.lcm(*(int(x.q) for x in row))
    v = [int(x * d) for x in row]
    g = math.gcd(*v)
    return [x // g for x in v]


def vp(x, p):
    x = abs(int(x))
    k = 0
    if not x:
        return 10**9
    while x % p == 0:
        x //= p
        k += 1
    return k


def run(h, m, a=3, eta=1, *, lift=False, quotient=False):
    st = time.monotonic()
    fd = field_data(h, 2, m, a, eta)
    r = monomial(26, a)
    z = [monomial(295, a**11), monomial(275, a**10)]
    b = fmpq(a, 2) ** 10
    ts = [ONE, ONE]
    sums = [ONE, ONE]
    for k in range(1, m + 1):
        for s in range(2):
            ts[s] = mul(mul(ts[s], power(r, k - 1)), z[s])
            sums[s] += ts[s]
    Xm = (sums[0] - b * sums[1] + b * ONE) * fmpq(eta, a**10)
    require(
        all(not Xm[e] for e in range(20) if e not in E),
        'all((not Xm[e] for e in range(20) if e not in E))',
    )
    col = [[], [], [], [], [], [], []]
    outs = []
    raw_c = []
    for A, C in fd:
        R = mul(A, Xm) - C
        for j in range(20):
            Ae = mul(monomial(j), A)
            Ce = mul(monomial(j), C)
            Re = mul(monomial(j), R)
            for k, e in enumerate(E):
                col[k].append(project(mul(monomial(e), Ae)))
            col[6].append(project(Re))
            outs.append([project(Ae), -project(Ce)])
            raw_c.append(project(Ce))
    ic = [integral(row) for row in col]
    oldlast = integral(raw_c)
    G = fmpz_mat([[ic[j][i] for j in range(7)] for i in range(60)])
    H, T = G.hnf(transform=True)
    require(
        T * G == H and abs(int(T.det())) == 1, 'T * G == H and abs(int(T.det())) == 1'
    )
    Z = fmpz_mat(
        [
            [T[i, j] for j in range(60)]
            for i in range(60)
            if not any(H[i, k] for k in range(7))
        ]
    ).lll()
    require(
        Z.nrows() == 53 and fmpz_mat(53, 7) == Z * G,
        'Z.nrows() == 53 and Z * G == fmpz_mat(53, 7)',
    )
    raw = fmpq_mat(outs)
    require(
        fmpq_mat(Z) * raw == fmpq_mat(53, 2), 'fmpq_mat(Z) * raw == fmpq_mat(53, 2)'
    )
    eq = [[col[j][i] - PI[E[j]] * col[0][i] for i in range(60)] for j in range(1, 6)]
    ieq = [integral(x) for x in eq]
    D = math.lcm(*(int(x.q) for row in outs for x in row))
    GG = fmpz_mat(
        [
            [ieq[k][i] for k in range(5)] + [int(D * x) for x in outs[i]]
            for i in range(60)
        ]
    )
    HH = GG.hnf()
    im = [
        [int(HH[i, j]) for j in (5, 6)]
        for i in range(60)
        if not any(HH[i, j] for j in range(5)) and any(HH[i, j] for j in (5, 6))
    ]
    require(len(im) == 2, 'len(im) == 2')
    J = abs(int(fmpz_mat(im).det()))
    v2 = vp(J, 2)
    va = vp(J, a)
    odd = J // 2**v2 // a**va
    e = vp(math.gcd(*(x[0] for x in im)), a)
    rec = dict(
        h=h,
        m=m,
        a=a,
        eta=eta,
        eq_rank=7,
        null_rank=53,
        original_constant_row_bits=max(abs(x).bit_length() for x in oldlast),
        boundary_row_bits=max(abs(x).bit_length() for x in ic[6]),
        first_six_bits=max(abs(x).bit_length() for row in ic[:6] for x in row),
        reduced_null_basis_l1_bits=max(
            sum(abs(int(Z[i, j])) for j in range(60)).bit_length() for i in range(53)
        ),
        e=e,
        v2J=v2,
        vaJ=va,
        other_index_bits=odd.bit_length(),
        other_index_hex=hex(odd),
        seconds=time.monotonic() - st,
    )
    if lift:
        HH, TT = GG.hnf(transform=True)
        ii = [
            i
            for i in range(60)
            if not any(HH[i, j] for j in range(5)) and any(HH[i, j] for j in (5, 6))
        ]
        require(len(ii) == 2, 'len(ii) == 2')
        IM = fmpz_mat([[HH[i, j] for j in (5, 6)] for i in ii])
        UP = fmpz_mat([[TT[i, j] for j in range(60)] for i in ii])
        N = a**e
        cc = fmpz_mat(
            [[int(IM[i, 1]) % N] + [int(i == j) for j in range(2)] for i in range(2)]
            + [[N, 0, 0]]
        ).hnf()
        BM = fmpz_mat([[cc[i, j] for j in (1, 2)] for i in range(3) if cc[i, 0] == 0])
        BI = BM * IM
        BU = BM * UP
        require(
            all(int(BI[i, j]) % N == 0 for i in range(2) for j in range(2)),
            'all((int(BI[i, j]) % N == 0 for i in range(2) for j in range(2)))',
        )
        vv = [[int(BI[i, j]) // N for j in range(2)] for i in range(2)]
        trans = [[1, 0], [0, 1]]
        norm = lambda v: sum(x * x for x in v)
        while True:
            if norm(vv[1]) < norm(vv[0]):
                vv.reverse()
                trans.reverse()
            num = sum((x * y for x, y in zip(*vv)))
            den = norm(vv[0])
            q = (2 * num + den) // (2 * den)
            vv[1] = [y - q * x for x, y in zip(*vv)]
            trans[1] = [y - q * x for x, y in zip(*trans)]
            if norm(vv[0]) <= norm(vv[1]):
                break
        BU = fmpz_mat(trans) * BU
        Zq = fmpq_mat(Z)
        coeff = fmpq_mat(BU) * Zq.transpose() * (Zq * Zq.transpose()).inv()
        k0 = m + h + 1
        L = 2 * h + 2
        tail20 = 26 * (k0 * (k0 - 1) // 2 - k0 * L) + 275 * (k0 - L) - 200
        K = vp(D, 2) + (tail20 - 3 + 19) // 20
        rp = fmpq(821, 1000)
        zp = fmpq(234, 1000)
        expo = k0 * (k0 - 1) // 2 - k0 * L
        kap = (
            D
            * fmpq(4, a**10)
            * (1 + fmpq(a, 2) ** 10)
            * fmpq(9, 4) ** (2 * h)
            * rp**expo
            * zp ** (k0 - L)
            / (1 - zp)
        )
        if quotient:
            Ustar = fmpq_mat(BU) - coeff * Zq
            p = math.floor(math.log2(int(kap.p)) - math.log2(int(kap.q))) + 10
            GGq = Ustar * Ustar.transpose() * fmpq(2) ** (2 * p)
            for i in range(2):
                for j in range(2):
                    GGq[i, j] += N * N * vv[i][0] * vv[j][0]
            tr = [[1, 0], [0, 1]]

            def dot(u, v):
                return sum(
                    (u[i] * v[j] * GGq[i, j] for i in range(2) for j in range(2)),
                    fmpq(0),
                )

            steps = 0
            while True:
                if dot(tr[1], tr[1]) < dot(tr[0], tr[0]):
                    tr.reverse()
                zz = dot(tr[0], tr[1]) / dot(tr[0], tr[0])
                q = (2 * int(zz.p) + int(zz.q)) // (2 * int(zz.q))
                tr[1] = [y - q * x for x, y in zip(*tr)]
                steps += 1
                if dot(tr[0], tr[0]) <= dot(tr[1], tr[1]):
                    break
            require(steps < 10000, 'steps < 10000')
            BU = fmpz_mat(tr) * BU
            coeff = fmpq_mat(tr) * coeff
            vv = [
                [sum(tr[i][j] * vv[j][k] for j in range(2)) for k in range(2)]
                for i in range(2)
            ]
            rec['quotient_gauss_steps'] = steps
        best = None
        passed = 0
        for x in range(-8, 9):
            for y in range(-8, 9):
                if not (x or y):
                    continue
                c1 = N * (x * vv[0][0] + y * vv[1][0])
                c0 = -N * (x * vv[0][1] + y * vv[1][1])
                cv = [x * coeff[0, j] + y * coeff[1, j] for j in range(53)]
                rounded = [(2 * int(v.p) + int(v.q)) // (2 * int(v.q)) for v in cv]
                uu = [
                    x * int(BU[0, j])
                    + y * int(BU[1, j])
                    - sum(rounded[i] * int(Z[i, j]) for i in range(53))
                    for j in range(60)
                ]
                l1 = sum(map(abs, uu))
                if abs(c1) * int(kap.q) <= int(kap.p) * l1:
                    continue
                passed += 1
                content = math.gcd(c1, c0)
                oddcontent = content >> vp(content, 2)
                pp = [c1 // oddcontent, c0 // oddcontent]
                margin = K - sum(map(abs, pp)).bit_length()
                if best is None or margin > best['margin']:
                    best = dict(
                        margin=margin,
                        combo=[x, y],
                        input_bits=l1.bit_length(),
                        u=[str(z) for z in uu],
                        primitive=[str(z) for z in pp],
                    )
        if best:
            uu = list(map(int, best['u']))
            pair = fmpq_mat([uu]) * raw
            pp = list(map(int, best['primitive']))
            require(
                pair[0, 0] * pp[1] + pair[0, 1] * pp[0] == 0,
                'pair[0, 0] * pp[1] + pair[0, 1] * pp[0] == 0',
            )
            require(
                all(sum(uu[i] * ieq[j][i] for i in range(60)) == 0 for j in range(5)),
                'all((sum((uu[i] * ieq[j][i] for i in range(60))) == 0 for j in range(5)))',
            )
            rho = bank(a, eta, 10, K + 256)
            ev = (pp[0] * rho - pp[1]) % (1 << K + 256)
            require(vp(ev, 2) >= K, 'vp(ev, 2) >= K')
            best['value'] = vp(ev, 2)
            rec['witness'] = dict(h=h, m=m, K=K, **best)
        rec['lift'] = dict(
            K=K,
            passing_combinations=passed,
            best={k: v for k, v in best.items() if k not in ('u', 'primitive')}
            if best
            else None,
        )
        rec['seconds'] = time.monotonic() - st
    return rec
