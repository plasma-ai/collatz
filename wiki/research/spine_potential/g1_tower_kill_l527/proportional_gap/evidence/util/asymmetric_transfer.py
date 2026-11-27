"""Exact local connections and arithmetic cost of their long products."""

from __future__ import annotations

import math
import time

from util.asymmetric_windows import (
    ONE,
    ZERO,
    coords,
    det3,
    expected,
    fmpq,
    fmpz_mat,
    forms,
    inv,
    log2int,
    monomial,
    mul,
    polyeval,
    polymul,
    power,
    project,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def connection(h, m, d, a=3):
    q = monomial(26, a)
    z0, z1 = (monomial(295, a**11), monomial(275, a**10))
    us = [mul(power(q, -(m - d - j)), inv(z0)) for j in range(3)]
    vs = [mul(power(q, -(m + d + j + 1)), inv(z1)) for j in range(3)]
    ws = [mul(power(q, -(m + h + 1)), inv(z)) for z in [z0, z1]]
    rn = power(q, 2 * h)
    R = polymul([-us[0], ONE], [-vs[2], ONE]) + [ZERO]
    ep = polymul([-ws[0], ONE], [-ws[1], ONE])
    for j in range(3):
        R[j + 1] -= mul(rn, ep[j])
    U = []
    for j in range(4):
        p = [ONE]
        for x in us[:j] + vs[j:]:
            p = polymul(p, [-x, ONE])
        U.append(p)
    c0 = mul(polyeval(R, us[0]), inv(polyeval(U[0], us[0])))
    c3 = mul(polyeval(R, vs[2]), inv(polyeval(U[3], vs[2])))
    c1 = mul(
        polyeval(R, us[1]) - mul(c0, polyeval(U[0], us[1])), inv(polyeval(U[1], us[1]))
    )
    c2 = -rn - c0 - c1 - c3
    cs = [c0, c1, c2, c3]
    require(
        all(
            (
                sum((mul(cs[j], U[j][i]) for j in range(4)), ZERO) == R[i]
                for i in range(4)
            )
        ),
        'Exact obligation: all((sum((mul(cs[j], U[j][i]) for j in range(4)), ZERO) == R[i] for i in range(4)))',
    )
    beta = fmpq(a, 2)
    F = lambda n: ONE - power(q, n) * beta
    P = lambda n: mul(ONE - power(q, n), F(n))
    Pm = lambda n: mul(ONE - power(q, n), ONE - power(q, n) / beta)
    dt = mul(
        power(q, 2 * d) * beta,
        mul(
            mul(P(h + d + 1), inv(Pm(h - d - 2))),
            mul(mul(F(2 * d + 4), F(2 * d + 5)), inv(mul(F(2 * d + 1), F(2 * d + 2)))),
        ),
    )
    require(dt == -mul(c0, inv(c3)), 'Exact obligation: dt == -mul(c0, inv(c3))')
    return (cs, dt)


def scale(h, m, d, a):
    _, _, _, be, D, _ = expected(h, m, d)
    return fmpq(2) ** ((D + 19) // 20) * fmpq(a) ** (-be)


def matrix_stats(cols):
    cc = [c for col in cols for x in col for c in coords(x)]
    den = math.lcm(*(int(c.q) for c in cc))
    maxnum = max((abs(int(c * den)) for c in cc))
    ordinary = max((sum((abs(c) for c in coords(x))) for col in cols for x in col))
    return dict(
        den_bits=den.bit_length(),
        num_bits=maxnum.bit_length(),
        arch_log2=round(log2int(ordinary.p) - log2int(ordinary.q), 5),
    )


def transfer(h, m, D, a=3, check=False, hnf=False, quotient=False):
    start = time.monotonic()
    ds = list(range(-D, D + 2))
    require(
        D >= 1 and h > D + 1 and (m - D - 1 >= 2 * h),
        'Exact obligation: D >= 1 and h > D + 1 and (m - D - 1 >= 2 * h)',
    )
    cs = [[ONE, ZERO, ZERO], [ZERO, ONE, ZERO], [ZERO, ZERO, ONE]]
    dp = ONE
    for d in range(-D, D - 1):
        gam, dt = connection(h, m, d, a)
        nxt = [
            -mul(sum((mul(gam[j], cs[-3 + j][i]) for j in range(3)), ZERO), inv(gam[3]))
            for i in range(3)
        ]
        cs.append(nxt)
        dp = mul(dp, dt)
    require(len(cs) == len(ds), 'Exact obligation: len(cs) == len(ds)')
    require(det3(cs[-3:]) == dp, 'Exact obligation: det3(cs[-3:]) == dp')
    q = monomial(26, a)
    be = fmpq(a, 2)
    F = lambda n: ONE - power(q, n) * be
    Fm = lambda n: ONE - power(q, n) / be
    end = ONE
    for n in range(2 * D - 1, 2 * D + 2):
        end = mul(end, F(n))
    for n in range(-2 * D + 1, -2 * D + 4):
        end = mul(end, inv(F(n)))
    telescoped = power(q, -2 * (2 * D - 1)) * be ** (2 * D - 1)
    telescoped = mul(
        telescoped, mul(ONE - power(q, h + D - 1), inv(ONE - power(q, h - D)))
    )
    for n in range(h - D + 1, h + D):
        telescoped = mul(telescoped, F(n))
    for n in range(h - D, h + D - 1):
        telescoped = mul(telescoped, inv(Fm(n)))
    telescoped = mul(telescoped, end)
    require(telescoped == dp, 'Exact obligation: telescoped == dp')
    ss = [scale(h, m, d, a) for d in ds]
    safe = [[x * ss[j] / ss[i] for i, x in enumerate(col)] for j, col in enumerate(cs)]
    if check:
        fs = [forms(h, m, d, a) for d in ds]
        for j, col in enumerate(cs):
            for ix in [0, 1]:
                require(
                    sum((mul(col[i], fs[i][ix]) for i in range(3)), ZERO) == fs[j][ix],
                    'Exact obligation: sum((mul(col[i], fs[i][ix]) for i in range(3)), ZERO) == fs[j][ix]',
                )
            for ix in [0, 1]:
                require(
                    sum((mul(col[i], fs[i][2][ix]) for i in range(3)), ZERO)
                    == fs[j][2][ix],
                    'Exact obligation: sum((mul(col[i], fs[i][2][ix]) for i in range(3)), ZERO) == fs[j][2][ix]',
                )
    answer = dict(
        h=h,
        m=m,
        D=D,
        a=a,
        raw=matrix_stats(cs),
        safe=matrix_stats(safe),
        determinant=matrix_stats([[dp]]),
    )
    if hnf or quotient:
        den = math.lcm(*(int(c.q) for col in safe for x in col for c in coords(x)))
        rows = []
        for col in safe:
            for j in range(20):
                rows.append(
                    [int(c * den) for x in col for c in coords(mul(monomial(j), x))]
                )
        M = fmpz_mat(rows)
        H = M.hnf()
        require(H.rank() == 60, 'Exact obligation: H.rank() == 60')
        image = math.prod((abs(int(H[i, i])) for i in range(60)))
        answer['source_image_logcovol'] = round(log2int(image) - 60 * log2int(den), 5)
        answer['source_image_den_bits'] = den.bit_length()
        adj = [det3(safe[j : j + 3]) for j in range(len(safe) - 2)]
        ad = math.lcm(*(int(c.q) for x in adj for c in coords(x)))
        AM = fmpz_mat(
            [
                [int(c * ad) for c in coords(mul(monomial(j), x))]
                for x in adj
                for j in range(20)
            ]
        )
        AH = AM.hnf()
        ai = math.prod((abs(int(AH[i, i])) for i in range(20)))
        alc = log2int(ai) - 20 * log2int(ad)
        answer['adjacent_determinant_ideal_logcovol'] = round(alc, 5)
        answer['adjacent_ideal_gap'] = round(
            alc - log2int(image) + 60 * log2int(den), 5
        )
        if quotient:
            fs = [forms(h, m, d, a) for d in ds]
            acs = [[ss[j] * f[0], ss[j] * f[1]] for j, f in enumerate(fs)]
            X = [
                max((abs(int(c)) for x in ac for c in coords(x))).bit_length()
                for ac in acs
            ]
            E = [3, 8, 11, 15, 16]
            ws = [1, 2, 2, 2, 2]
            DR = []
            for A, C in acs:
                for j in range(20):
                    Aj = mul(monomial(j), A)
                    DR.append(
                        [
                            int(project(mul(Aj, monomial(e))) - w * project(Aj))
                            for e, w in zip(E, ws)
                        ]
                    )
            DM = fmpz_mat(DR)
            HD = DM.hnf()
            index5 = math.prod((abs(int(HD[i, i])) for i in range(5)))
            xmax = max(X)
            qweight = [1 << 2 * (xmax - X[j // 20]) for j in range(20 * len(ds))]
            MW = fmpz_mat(
                [
                    [int(M[i, j]) * qweight[i] for j in range(60)]
                    for i in range(len(qweight))
                ]
            )
            DW = fmpz_mat(
                [
                    [int(DM[i, j]) * qweight[i] for j in range(5)]
                    for i in range(len(qweight))
                ]
            )
            gram60 = M.transpose() * MW
            gram5 = DM.transpose() * DW
            det60 = int(gram60.det())
            det5 = int(gram5.det())
            require(
                det60 > 0 and det5 > 0 and (index5 > 0),
                'Exact obligation: det60 > 0 and det5 > 0 and (index5 > 0)',
            )
            lc = (
                0.5 * (log2int(det5) - log2int(det60))
                + log2int(image)
                - log2int(index5)
            )
            lc += 55 * (xmax - min(X))
            answer['quotient_logcovol'] = round(lc, 5)
            answer['quotient_largest_input_lower'] = round(
                lc / 55 - 0.5 * math.log2(20 * len(ds)), 5
            )
            answer['weights_range'] = [0, xmax - min(X)]
            kk = m + h + 1
            rawv = 26 * (kk * (kk - 1) // 2 - 2 * h * kk) + 275 * (kk - 2 * h) - 200
            vv = [(rawv + 20 * ((expected(h, m, d)[4] + 19) // 20)) // 20 for d in ds]
            answer['uniform_input_budget'] = (
                min(vv) - min(X) - (800 * len(ds)).bit_length()
            )
    answer['seconds'] = round(time.monotonic() - start, 3)
    return answer
