"""Rational-normalization repair of the two-point field construction.

Take H=H0 U, U in Z[t][v], t^20=2. Impose A(1) in Q by exact
integer row-HNF on nineteen field coordinates. No field inverse and no
bank digits enter construction. Dyadic lower bounds use the source tail.
"""

from __future__ import annotations

import math
import time

from flint import fmpq, fmpz_mat

from .core import bank, evalmod, vp
from .exact import require
from .field_descent import ONE, ZERO, inv, monomial, mul, power, project


def run(h, l, m=None, a=3, eta=1, kernel_test=False):
    start = time.monotonic()
    if m is None:
        m = 5 * h + 2 * l
    N = 2 * h
    D = N + l
    require(m >= D, 'Exact obligation: m >= D')
    r = monomial(26, a)
    c = monomial(295, a**11)
    z = [c, c * fmpq(a, 2)]
    sourceh = fmpq(a, 2) ** 10
    H = [ONE]
    for s in range(2):
        for k in range(m + 1, m + h + 1):
            node = mul(power(r, -k), inv(z[s]))
            nxt = [ZERO] * (len(H) + 1)
            for i, coef in enumerate(H):
                nxt[i] -= mul(node, coef)
                nxt[i + 1] += coef
            H = nxt
    partial = []
    for s in range(2):
        vals = [ZERO]
        for k in range(m + 1):
            vals.append(vals[-1] + mul(power(r, k * (k - 1) // 2), power(z[s], k)))
        partial.append(vals)
    rational_rows = []
    field_data = []
    for j in range(l + 1):
        av = [
            mul(coef, power(r, -(i + j) * (i + j + 1) // 2)) for i, coef in enumerate(H)
        ]
        A = sum(av, ZERO)
        Bs = [
            sum(
                (mul(coef, partial[s][m - i - j + 1]) for i, coef in enumerate(av)),
                ZERO,
            )
            for s in range(2)
        ]
        C = (Bs[0] - sourceh * Bs[1] + sourceh * A) * fmpq(eta, a**10)
        field_data.append((A, C))
        for s in range(2):
            for k in range(m + 1, m + h + 1):
                val = sum(
                    (
                        mul(
                            coef,
                            mul(
                                power(r, (k - i - j) * (k - i - j - 1) // 2),
                                power(z[s], k - i - j),
                            ),
                        )
                        for i, coef in enumerate(av)
                    ),
                    ZERO,
                )
                require(not val, 'Exact obligation: not val')
        for e in range(20):
            te = monomial(e)
            Ae = mul(te, A)
            Ce = mul(te, C)
            rational_rows.append([Ae[k] for k in range(1, 20)] + [-project(Ce), Ae[0]])
    local = []
    for j, (A, C) in enumerate(field_data):
        alpha = (N + j) * (N + j + 1) // 2
        beta = (N + j) * (m + 11) - m * (m + 21) // 2 - 10
        gamma = 13 * m * m + 282 * m - (N + j) * (26 * m + 295)
        unitA = A * fmpq(a) ** (-alpha)
        unitC = C * fmpq(a) ** (-beta)
        expectedA = monomial(-26 * alpha)
        expectedC = (monomial(gamma) - monomial(gamma - 6)) * eta

        def min_order(F):
            return min((vp(v.p, a) - vp(v.q, a) for v in F if v), default=10**9)

        require(
            min_order(A) == alpha and min_order(C) == beta,
            'Exact obligation: min_order(A) == alpha and min_order(C) == beta',
        )
        require(
            min_order(unitA - expectedA) >= 1,
            'Exact obligation: min_order(unitA - expectedA) >= 1',
        )
        require(
            min_order(unitC - expectedC) >= 1,
            'Exact obligation: min_order(unitC - expectedC) >= 1',
        )
        local.append(dict(alpha=alpha, beta=beta, gamma=gamma))
    if l:
        A0, C0 = field_data[0]
        A1, C1 = field_data[1]
        W = mul(A1, C0) - mul(A0, C1)
        require(W, 'Exact obligation: W')
        require(
            min_order(W) == local[1]['alpha'] + local[0]['beta'],
            "Exact obligation: min_order(W) == local[1]['alpha'] + local[0]['beta']",
        )
    denominator = math.lcm(*(int(v.q) for row in rational_rows for v in row))
    expected_d = -(-(52 * h * m + 26 * h * h + 596 * h + 13 * l * (l + 1)) // 20)
    expected_b = max(0, -local[0]['beta'])
    require(
        denominator == (1 << expected_d) * a**expected_b,
        'Exact obligation: denominator == (1 << expected_d) * a ** expected_b',
    )
    matrix = fmpz_mat([[int(v * denominator) for v in row] for row in rational_rows])
    HNF, transform = matrix.hnf(transform=True)
    require(
        transform * matrix == HNF and abs(int(transform.det())) == 1,
        'Exact obligation: transform * matrix == HNF and abs(int(transform.det())) == 1',
    )
    selected = [
        i
        for i in range(HNF.nrows())
        if not any(HNF[i, j] for j in range(19)) and any(HNF[i, j] for j in (19, 20))
    ]
    basis = fmpz_mat([[HNF[i, j] for j in (19, 20)] for i in selected])
    red, U = basis.lll(transform=True)
    require(
        U * basis == red and abs(int(U.det())) == 1,
        'Exact obligation: U * basis == red and abs(int(U.det())) == 1',
    )
    witnesses = U * fmpz_mat(
        [[transform[i, j] for j in range(transform.ncols())] for i in selected]
    )
    k0 = m + h + 1
    tail20 = 26 * (k0 * (k0 - 1) // 2 - k0 * D) + 275 * (k0 - D) - 200
    tail_lower = -(-(tail20 - 3) // 20)
    K = tail_lower + vp(denominator, 2)
    out = dict(
        h=h,
        l=l,
        m=m,
        a=a,
        eta=eta,
        variables=20 * (l + 1),
        matrix_rank=matrix.rank(),
        rational_rank=basis.rank(),
        denominator_bits=denominator.bit_length(),
        denominator_v2=vp(denominator, 2),
        tail_lower=tail_lower,
        K=K,
        local=local,
        rows=[],
    )
    if kernel_test:
        constraints = fmpz_mat(
            [[matrix[i, j] for j in range(19)] for i in range(matrix.nrows())]
        )
        KH, KT = constraints.hnf(transform=True)
        require(
            KT * constraints == KH and abs(int(KT.det())) == 1,
            'Exact obligation: KT * constraints == KH and abs(int(KT.det())) == 1',
        )
        indices = [i for i in range(KH.nrows()) if not any(KH[i, j] for j in range(19))]
        kernel = fmpz_mat([[KT[i, j] for j in range(KT.ncols())] for i in indices])
        KR, KU = kernel.lll(transform=True)
        require(
            KU * kernel == KR and abs(int(KU.det())) == 1,
            'Exact obligation: KU * kernel == KR and abs(int(KU.det())) == 1',
        )
        images = KR * matrix
        require(
            all(not images[i, j] for i in range(images.nrows()) for j in range(19)),
            'Exact obligation: all((not images[i, j] for i in range(images.nrows()) for j in range(19)))',
        )
        kdata = []
        for i in range(images.nrows()):
            uheight = sum(abs(int(KR[i, j])) for j in range(KR.ncols())).bit_length()
            pp = [int(images[i, j]) for j in (19, 20)]
            if not any(pp):
                kdata.append(dict(row=i, coefficient_bits=uheight, zero_image=True))
                continue
            ct = math.gcd(*pp)
            prim = [v // ct for v in pp]
            HH = sum(map(abs, prim)).bit_length()
            VV = K - vp(ct, 2)
            kdata.append(
                dict(
                    row=i,
                    coefficient_bits=uheight,
                    zero_image=False,
                    H=HH,
                    lower_value=VV,
                    margin=VV - HH,
                    constant_mod_a=prim[0] % a,
                    linear_mod_a=prim[1] % a,
                    polynomial_hex=[hex(v) for v in prim],
                )
            )
        out['kernel_test'] = dict(
            dimension=kernel.nrows(),
            image_rank=fmpz_mat(
                [[images[i, j] for j in (19, 20)] for i in range(images.nrows())]
            ).rank(),
            zero_images=sum(item['zero_image'] for item in kdata),
            rows=kdata,
        )
    primitive = []
    for i in range(red.nrows()):
        row = [int(red[i, j]) for j in range(2)]
        content = math.gcd(*row)
        pp = [v // content for v in row]
        primitive.append(pp)
        lower = K - vp(content, 2)
        Hbits = sum(map(abs, pp)).bit_length()
        coeff = [int(witnesses[i, j]) for j in range(witnesses.ncols())]
        A = sum(
            (
                mul(monomial(e), field_data[j][0]) * coeff[20 * j + e]
                for j in range(l + 1)
                for e in range(20)
            ),
            ZERO,
        )
        C = sum(
            (
                mul(monomial(e), field_data[j][1]) * coeff[20 * j + e]
                for j in range(l + 1)
                for e in range(20)
            ),
            ZERO,
        )
        require(
            all(A[k] == 0 for k in range(1, 20)),
            'Exact obligation: all((A[k] == 0 for k in range(1, 20)))',
        )
        require(
            [int(-project(C) * denominator), int(A[0] * denominator)] == row,
            'Exact obligation: [int(-project(C) * denominator), int(A[0] * denominator)] == row',
        )
        precision = max(4096, 2 * Hbits + 1024, K + 1024)
        rho = bank(a, eta, 10, precision)
        val = evalmod(pp, rho, 1 << precision)
        require(
            val and vp(val, 2) >= lower, 'Exact obligation: val and vp(val, 2) >= lower'
        )
        rec = dict(
            H=Hbits,
            lower_value=lower,
            observed_value=vp(val, 2),
            margin=lower - Hbits,
            content_v2=vp(content, 2),
            content_bits=abs(content).bit_length(),
            constant_mod_a=pp[0] % a,
            linear_mod_a=pp[1] % a,
            polynomial_hex=[hex(v) for v in pp],
            witness_hex=[hex(v) for v in coeff],
        )
        out['rows'].append(rec)
    out['seconds'] = round(time.monotonic() - start, 3)
    return out
