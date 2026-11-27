"""Eligible full diagonal Bernstein banks after a paid source delay.

The Pascal basis is integral and unimodular on (1-X)Z[X]. Full reduced
intrinsic bases, all projection content and the original source are paid.
Numerical LP proposes a circuit; integer arithmetic certifies it.
"""

from checks import require
import json
import random
import sys
import warnings
from fractions import Fraction as F
from math import ceil, comb, gcd, isqrt, log
import pair_tools as pt
import maximal_faces
import numpy as np
from arithmetic import Case, kernel_lattice, orbit, rows
from flint import fmpz_mat
from scipy.optimize import OptimizeWarning, linprog


def delay(n, a, b, M, lower=F(1)):
    r = F(a, b)
    c = F(M, a - b)
    m = max(1, ceil((log(c) + (n - 1) * log(2) - n * log(r - 1) - log(lower)) / log(r)))

    def good(t):
        return lower * r**t * (r - 1) ** n > c * 2 ** (n - 1)

    while not good(m):
        m += 1
    while m > 1 and good(m - 1):
        m -= 1
    require(
        'delayed_banks: all((lower * r ** m * (r - 1) ** d > c * 2 ** (d - 1) for d in range(1, n + 1)))',
        all((lower * r**m * (r - 1) ** d > c * 2 ** (d - 1) for d in range(1, n + 1))),
    )
    return m


def run(name, e, m, n, K, a, b, M, C=None, Xi=F(2)):
    h = m + n - 1
    require('delayed_banks: len(e) >= h + K + 1', len(e) >= h + K + 1)
    A = [
        [
            sum(((-1) ** i * comb(d, i) * e[m + d + k - i] for i in range(d + 1)))
            for d in range(1, n + 1)
        ]
        for k in range(K)
    ]
    H = [[e[m + i + 1 + k] - e[m + i + k] for i in range(n)] for k in range(K)]
    Z = rows(fmpz_mat(kernel_lattice(H, n)).lll())
    if not Z:
        return dict(name=name, m=m, n=n, h=h, K=K, status='zero_kernel')
    basis = []
    for z in Z:
        alpha = list(reversed(z))
        B = alpha + [0]
        for i, v in enumerate(alpha):
            B[i + 1] -= v
        require('delayed_banks: gcd(*B) == gcd(*z) == 1', gcd(*B) == gcd(*z) == 1)
        cc = [
            sum((alpha[j] * comb(n - 1 - j, d - 1) for j in range(n - d + 1)))
            for d in range(1, n + 1)
        ]
        rebuilt = [0] * (n + 1)
        for d, v in enumerate(cc, 1):
            for i in range(d + 1):
                rebuilt[n - d + i] += v * (-1) ** i * comb(d, i)
        require('delayed_banks: rebuilt == B', rebuilt == B)
        require(
            'delayed_banks: all((sum((row[j] * cc[j] for j in range(n))) == 0 for row in A))',
            all((sum((row[j] * cc[j] for j in range(n))) == 0 for row in A)),
        )
        basis.append(B)
    xi = C.xi if C else Xi
    weighted = Case(name, e, None, a, b, M, xi).weighted(basis, h, K)
    prices = []
    nonzero = []
    for B in weighted:
        require(
            'delayed_banks: gcd(*B) == 1 and sum(B) == 0', gcd(*B) == 1 and sum(B) == 0
        )
        require(
            'delayed_banks: all((sum((B[i] * e[k - i] for i in range(n + 1))) == 0 for k in range(h + 1, h + K + 1)))',
            all(
                (
                    sum((B[i] * e[k - i] for i in range(n + 1))) == 0
                    for k in range(h + 1, h + K + 1)
                )
            ),
        )
        q = sum((v * a ** (h - i) * b**i for i, v in enumerate(B)))
        price = pt.price(B, q, xi, a, b, M, h, K)
        prices.append(price)
        if C:
            S = sum((B[i] * C.ys[h + 1 - i] for i in range(n + 1)))
            require(
                'delayed_banks: S % b ** K == 0 and price >= F(abs(S), b ** K)',
                S % b**K == 0 and price >= F(abs(S), b**K),
            )
            if S:
                nonzero.append((price, S // b**K))
    eligibility = (
        [
            sum(((-1) ** i * comb(d, i) * C.ys[m + d - i] for i in range(d + 1))) > 0
            for d in range(1, n + 1)
        ]
        if C
        else [True] * n
    )
    rec = dict(
        name=name,
        a=a,
        b=b,
        M=M,
        m=m,
        n=n,
        h=h,
        K=K,
        rank=len(Z),
        all_diagonal_columns_eligible=all(eligibility),
        ineligible_orders=[d for d, z in enumerate(eligibility, 1) if not z],
        primitive_basis_max_price_log=log(max(prices).numerator)
        - log(max(prices).denominator),
        primitive_basis_mass=sum((sum(map(abs, z)) for z in Z)),
        paid_basis_rows=sum((p < 1 for p in prices)),
    )
    if C:
        rec['nonzero_source_basis_rows'] = len(nonzero)
        if nonzero:
            P, u = min(nonzero)
            rec.update(
                selected_source_price=str(P),
                selected_charge=str(u),
                selected_source_price_log=log(P.numerator) - log(P.denominator),
            )
    scaled = np.array(
        [[F(v, 2**d) for d, v in enumerate(row, 1)] for row in A], dtype=float
    )
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', OptimizeWarning)
        lp = linprog(
            np.zeros(n),
            A_eq=np.vstack([scaled, np.ones(n)]),
            b_eq=[0] * K + [1],
            bounds=(0, None),
            method='highs-ds',
            options={'threads': 1},
        )
    if not lp.success:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', OptimizeWarning)
            dual = linprog(
                np.zeros(K),
                A_ub=-scaled.T,
                b_ub=-np.ones(n),
                bounds=[(None, None)] * K,
                method='highs-ds',
                options={'threads': 1},
            )
        if dual.success:
            for scale in (1, 10**3, 10**6, 10**10, 10**16):
                v = [round(x * scale) for x in dual.x]
                if all((sum((v[k] * A[k][j] for k in range(K))) > 0 for j in range(n))):
                    g = gcd(*v)
                    v = [x // g for x in v]
                    return dict(rec, status='exact_separator', separator=v)
        return dict(rec, status='numeric_unresolved')
    recovered = False
    for tol in (1e-09, 1e-12, 1e-15, 0):
        support = [j for j, v in enumerate(lp.x) if v > tol]
        LL = kernel_lattice([[row[j] for j in support] for row in A], len(support))
        if len(LL) == 1 and all(LL[0]) and (not min(LL[0]) < 0 < max(LL[0])):
            coeff = LL[0]
            if max(coeff) < 0:
                coeff = [-v for v in coeff]
            recovered = True
            break
    if not recovered:
        for D in (1, 2, 3, 4, 8, 16, n):
            tri = maximal_faces.solve(
                e[m - 1 : m + n + K], n, K, a, b, M, eligible=False, max_order=D
            )
            if tri['status'] == 'face':
                break
        if tri['status'] != 'face':
            return dict(
                rec, status='numeric_support_unresolved', fallback=tri['status']
            )
        bb = tri['primitive_beta']
        alpha = []
        total = 0
        for v in bb[:-1]:
            total += v
            alpha.append(total)
        require('delayed_banks: total + bb[-1] == 0', total + bb[-1] == 0)
        cc = [
            sum((alpha[j] * comb(n - 1 - j, d - 1) for j in range(n - d + 1)))
            for d in range(1, n + 1)
        ]
        require(
            'delayed_banks: min(cc) >= 0 and max(cc) > 0 and (gcd(*cc) == 1)',
            min(cc) >= 0 and max(cc) > 0 and (gcd(*cc) == 1),
        )
        require(
            'delayed_banks: all((sum((x * y for x, y in zip(row, cc))) == 0 for row in A))',
            all((sum((x * y for x, y in zip(row, cc))) == 0 for row in A)),
        )
        support = [j for j, v in enumerate(cc) if v]
        coeff = [cc[j] for j in support]
        rec['face_recovery'] = 'exact_positive_Bernstein_expansion'
    require(
        'delayed_banks: min(coeff) > 0 and gcd(*coeff) == 1',
        min(coeff) > 0 and gcd(*coeff) == 1,
    )
    B = [0] * (n + 1)
    for j, v in zip(support, coeff):
        d = j + 1
        for i in range(d + 1):
            B[n - d + i] += v * (-1) ** i * comb(d, i)
    g = gcd(*B)
    require('delayed_banks: g > 0', g > 0)
    require('delayed_banks: g == 1', g == 1)
    q = sum((v * a ** (h - i) * b**i for i, v in enumerate(B)))
    require('delayed_banks: q > 0', q > 0)
    P = pt.price(B, q, xi, a, b, M, h, K)
    rec.update(
        status='exact_positive_face',
        orders=[j + 1 for j in support],
        circuit_mass=str(sum(coeff)),
        projection_content=g,
        primitive_beta=B,
        positive_circuit_price_log=log(P.numerator) - log(P.denominator),
    )
    if C and all(eligibility):
        S = sum((B[i] * C.ys[h + 1 - i] for i in range(n + 1)))
        require(
            'delayed_banks: S > 0 and S % b ** K == 0 and (P >= F(S, b ** K))',
            S > 0 and S % b**K == 0 and (P >= F(S, b**K)),
        )
        require('delayed_banks: nonzero', nonzero)
        rec.update(
            positive_circuit_charge=str(S // b**K), positive_circuit_price=str(P)
        )
    return rec


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'formal'
    if mode == 'formal':
        for K in (10, 20, 40):
            n = 2 * K
            for a, b, M in ((243, 128, 115), (9, 8, 1), (2187, 2048, 1)):
                m = delay(n, a, b, M)
                N = m + n + K
                state = 1
                lcg = []
                for _ in range(N):
                    state = (1664525 * state + 1013904223) % 2**32
                    lcg.append(state >> 31)
                for name, e in [
                    ('TM', [i.bit_count() % 2 for i in range(N)]),
                    ('LCG', lcg),
                    ('square', [isqrt(i + 2) - isqrt(i + 1) for i in range(N)]),
                ]:
                    print(json.dumps(run(name, e, m, n, K, a, b, M)), flush=True)
    elif mode == 'controls':
        for a in (3, 5):
            b = 2
            M = 1
            for K in (10, 20):
                n = 2 * K
                m = delay(n, a, b, M)
                guard = m + n + K
                ys, e = orbit(1, a, b, M, guard)
                require('delayed_banks: len(e) == guard', len(e) == guard)
                x = F(b, a)
                xi = (
                    1
                    + F(M, a) * sum((v * x**j for j, v in enumerate(e)))
                    + F(M, a - b) * x**guard
                )
                C = Case('complete_' + str(a), e, ys, a, b, M, xi)
                print(json.dumps(run(C.name, e, m, n, K, a, b, M, C)), flush=True)
        ys, e = orbit(1, 3, 2, -1, 40)
        require(
            'delayed_banks: ys == [1] * 41 and e == [1] * 40',
            ys == [1] * 41 and e == [1] * 40,
        )
        print(
            json.dumps(
                dict(
                    name='signed_complete_minus_fixed_cycle',
                    source=1,
                    guard=40,
                    all_differences_zero=True,
                )
            ),
            flush=True,
        )
    elif mode == 'actual':
        specs = [
            (
                'GE',
                2608289966896035103518189240573311,
                243,
                128,
                115,
                18,
                [(8, 4), (8, 7), (9, 7), (10, 7), (11, 6), (12, 5)],
            ),
            (
                'T1',
                1,
                3,
                2,
                1,
                250,
                [(120, K) for K in (70, 80, 90, 100, 110, 115, 118)],
            ),
            ('literal9', 61132856, 9, 8, 1, 8, [(4, 3)]),
            ('literal2187', 1701280529502199655554463744, 2187, 2048, 1, 8, [(4, 3)]),
        ]
        for name, y, a, b, M, guard, cuts in specs:
            ys, e = orbit(y, a, b, M, guard)
            require('delayed_banks: len(e) == guard', len(e) == guard)
            x = F(b, a)
            xi = (
                y
                + F(M, a) * sum((v * x**j for j, v in enumerate(e)))
                + F(M, a - b) * x**guard
            )
            C = Case(name, e, ys, a, b, M, xi)
            for h, K in cuts:
                print(json.dumps(run(name, e, 1, h, K, a, b, M, C)), flush=True)
        y = 2608289966896035103518189240573311
        a, b, M = (243, 128, 115)
        ys, e = orbit(y, a, b, M, 18)
        C = Case('GE_delayed', e, ys, a, b, M, F(y + 1))
        for K in (1, 2, 3):
            n = 2 * K
            m = delay(n, a, b, M)
            require('delayed_banks: m + n + K <= 18', m + n + K <= 18)
            print(json.dumps(run('GE_delayed', e, m, n, K, a, b, M, C)), flush=True)


if __name__ == '__main__':
    main()
