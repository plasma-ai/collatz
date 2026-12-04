"""Exact owned arithmetic checks; finite scope is stated on the evidence page."""

from __future__ import annotations

import math

import gmpy2 as g
from gmpy2 import mpq, mpz

from .history_common import lg, out23, three_term, v2
from .history_pairs import prefix_data
from .history_support import check as _check


def toll_prices(M, edges):
    m, B, E, p = prefix_data(M, edges)
    rows = []
    for i in range(1, len(edges)):
        d, k, c = edges[i]
        a, b = (p[i], p[i + 1])
        u, v, w = (b['T'], -(mpz(3) ** d) * a['T'], -(mpz(c) << B[i]))
        _check(u + v + w == 0, 'history_repairs: u + v + w == 0')
        G = g.gcd(u, v)
        _check(G == g.gcd(a['T'], c), "history_repairs: G == g.gcd(a['T'], c)")
        Q = a['T'] * b['T'] // G**2
        H = b['T'] // G
        cert = three_term(u, v, w)
        _check(cert['sigma'] == B[i], "history_repairs: cert['sigma'] == B[i]")
        _check(
            cert['positive_exact'] == (mpz(1) << 100 * B[i] > Q**100 * H),
            "history_repairs: cert['positive_exact'] == (mpz(1) << 100 * B[i] > Q ** 100 * H)",
        )
        z = [u // G, v // G, w // G]
        H3 = max((abs(x) for x in z))
        Q3 = math.prod((out23(x) for x in z))
        rows.append(
            dict(
                i=i,
                sigma=B[i],
                logQ=lg(Q),
                logH=lg(H),
                logG=lg(G),
                log_original_C=lg(c),
                dyadic_gain=cert['gain'],
                dyadic_positive=cert['positive_exact'],
                all_place_gain=0.99 * lg(H3) - lg(Q3),
                all_place_positive=bool(H3**99 > Q3**100),
            )
        )
    return dict(
        count=len(rows),
        dyadic_positive=sum((r['dyadic_positive'] for r in rows)),
        all_place_positive=sum((r['all_place_positive'] for r in rows)),
        best_dyadic=max(rows, key=lambda r: r['dyadic_gain']) if rows else None,
        best_all_place=max(rows, key=lambda r: r['all_place_gain']) if rows else None,
        total_dyadic_price=-sum((r['dyadic_gain'] for r in rows)),
        source_toll_allowance=B[-1]
        - lg(M)
        - sum((lg(c) for d, k, c in edges))
        - 0.01 * (B[-1] + lg(m[-1])),
        rows=rows,
    )


def equal_clock_test(M, edges):
    _check(
        all((d == k for d, k, c in edges)),
        'history_repairs: all((d == k for d, k, c in edges))',
    )
    m, B, E, p = prefix_data(M, edges)
    S = mpq(p[-1]['T'], mpz(3) ** B[-1])
    bound = mpq(M) + mpq(4, 5)
    approximants = []
    for j in range(1, len(edges)):
        row = p[j]
        theta = mpq(row['pr'], row['qr'])
        Sj = mpq(row['T'], mpz(3) ** B[j])
        R = mpq(S - Sj, mpq(2, 3) ** B[j])
        _check(
            theta - S == mpq(2, 3) ** B[j] * (S - R) / (1 - mpq(2, 3) ** B[j]),
            'history_repairs: theta - S == mpq(2, 3) ** B[j] * (S - R) / (1 - mpq(2, 3) ** B[j])',
        )
        H = row['qr']
        err2 = mpq(1, mpz(1) << B[j] + v2(row['n']))
        _check(0 < theta < mpq(4, 5), 'history_repairs: 0 < theta < mpq(4, 5)')
        _check(
            H >= mpq(mpz(1) << B[j], bound),
            'history_repairs: H >= mpq(mpz(1) << B[j], bound)',
        )
        _check(err2 >= 1 / (bound * H), 'history_repairs: err2 >= 1 / (bound * H)')
        guard = R <= S / 2
        if guard:
            _check(
                abs(theta - S) * err2 >= S / 2 * mpq(2, 3) ** B[j] / (bound * H),
                'history_repairs: abs(theta - S) * err2 >= S / 2 * mpq(2, 3) ** B[j] / (bound * H)',
            )
        approximants.append(
            dict(
                j=j,
                tail_guard=bool(guard),
                log_g=lg(row['g']),
                v2_n=v2(row['n']),
                log_product=lg((abs(theta - S) * err2).numerator)
                - lg((abs(theta - S) * err2).denominator),
            )
        )
    blocks = []
    for j, (d, k, c) in enumerate(edges):
        backward = [m[j + 1]]
        for _ in range(k):
            backward.append((2 * backward[-1] + 1) // 3)
        banks = list(reversed(backward))
        _check(
            banks[0] == m[j] and banks[-1] == m[j + 1],
            'history_repairs: banks[0] == m[j] and banks[-1] == m[j + 1]',
        )
        digits = [2 * banks[r + 1] - 3 * banks[r] for r in range(k)]
        _check(
            all((x in (-1, 0, 1) for x in digits)),
            'history_repairs: all((x in (-1, 0, 1) for x in digits))',
        )
        _check(
            all((x >= 1 for x in banks)),
            'history_repairs: all((x >= 1 for x in banks))',
        )
        C = sum((mpz(3) ** (k - 1 - r) * (mpz(1) << r) * digits[r] for r in range(k)))
        _check(C == c, 'history_repairs: C == c')
        shiftedC = c + mpz(3) ** k - (mpz(1) << k)
        _check(
            (banks[-1] - 1) * (mpz(1) << k) == mpz(3) ** k * (banks[0] - 1) + shiftedC,
            'history_repairs: (banks[-1] - 1) * (mpz(1) << k) == mpz(3) ** k * (banks[0] - 1) + shiftedC',
        )
        _check(
            shiftedC
            == sum(
                (
                    mpz(3) ** (k - 1 - r) * (mpz(1) << r) * (digits[r] + 1)
                    for r in range(k)
                )
            ),
            'history_repairs: shiftedC == sum((mpz(3) ** (k - 1 - r) * (mpz(1) << r) * (digits[r] + 1) for r in range(k)))',
        )
        _check(
            all((0 <= x + 1 <= 2 for x in digits)),
            'history_repairs: all((0 <= x + 1 <= 2 for x in digits))',
        )
        _check(
            not shiftedC**1000 <= mpz(1) << 951 * k,
            'history_repairs: not shiftedC ** 1000 <= mpz(1) << 951 * k',
        )
        blocks.append(
            dict(
                k=k,
                C=str(c),
                negative_digits=sum((x < 0 for x in digits)),
                positive_digits=sum((x > 0 for x in digits)),
                zeros=sum((x == 0 for x in digits)),
                shifted_toll_log=lg(shiftedC),
                toll_price_added=lg(shiftedC) - lg(c),
                digits=[int(x) for x in digits],
            )
        )
    return dict(
        approximants=approximants,
        blocks=blocks,
        refinement_extra_price=sum((x['toll_price_added'] for x in blocks)),
    )
