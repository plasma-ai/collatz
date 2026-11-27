"""Maximal eligible higher-difference faces, with exact circuit prices.

Floating LP only proposes a support. Exact integer kernels certify each
face or exact rational separators certify infeasibility. No formal word
is silently promoted to an ordinary infinite source.
"""

from checks import require
import json
import random
import sys
import warnings
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, isqrt, log
import pair_tools as pt
import numpy as np
from arithmetic import Case, kernel_lattice, orbit
from scipy.optimize import OptimizeWarning, linprog


def solve(
    e, h, K, a=243, b=128, M=115, C=None, eligible=True, objective=0, max_order=None
):
    r = F(a, b)
    c = F(M, a - b)
    cols, tags, scales = ([], [], [])
    for d in range(1, min(h, max_order if max_order is not None else h) + 1):
        f = [(-1) ** i * comb(d, i) for i in range(d + 1)]
        for m in range(1, h + 2 - d):
            if eligible and d > 1:
                good = (
                    sum((f[i] * C.ys[m + d - i] for i in range(d + 1))) > 0
                    if C
                    else r**m * (r - 1) ** d > c * 2 ** (d - 1)
                )
                if not good:
                    continue
            col = [
                sum((f[i] * e[m + d + k - i] for i in range(d + 1))) for k in range(K)
            ]
            cols.append(col)
            tags.append((m, d))
            scales.append(2**d)
    A = np.array(
        [[F(v, scale) for v in col] for col, scale in zip(cols, scales)], dtype=float
    ).T
    obj = []
    xi = C.xi if C else F(1)
    for (m, d), scale in zip(tags, scales):
        val = xi * r**m * (r - 1) ** d / b**K
        tail = c * 2 ** (d - 1) / a**K
        obj.append(float((val + tail) / scale) if objective else 0.0)
    if max(obj, default=0) > 0:
        z = max(obj)
        obj = [v / z for v in obj]
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', OptimizeWarning)
        res = linprog(
            obj,
            A_eq=np.vstack((A, np.ones(len(cols)))),
            b_eq=[0] * K + [1],
            bounds=(0, None),
            method='highs-ds',
            options={'threads': 1},
        )
    rec = dict(
        h=h,
        K=K,
        columns=len(cols),
        eligible=eligible,
        max_order=max((d for m, d in tags)),
    )
    if not res.success:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', OptimizeWarning)
            sep = linprog(
                np.zeros(K),
                A_ub=-A.T,
                b_ub=-np.ones(len(cols)),
                bounds=[(None, None)] * K,
                method='highs-ds',
                options={'threads': 1},
            )
        if not sep.success:
            return dict(rec, status='numeric_unresolved')
        for scale in (10**6, 10**10, 10**16):
            lam = [round(float(v) * scale) for v in sep.x]
            if all((sum((lam[k] * col[k] for k in range(K))) > 0 for col in cols)):
                g = gcd(*lam)
                lam = [v // g for v in lam]
                return dict(rec, status='separator', separator=lam)
        return dict(rec, status='numeric_unresolved')
    for tolerance in (1e-09, 1e-12, 1e-15, 0):
        support = [j for j, z in enumerate(res.x) if z > tolerance]
        small = [[cols[j][k] for j in support] for k in range(K)]
        L = kernel_lattice(small, len(support))
        if len(L) == 1 and (not min(L[0]) < 0 < max(L[0])) and all(L[0]):
            break
    else:
        return dict(rec, status='numeric_support_unresolved', support=len(support))
    coeff = L[0]
    if max(coeff) < 0:
        coeff = [-v for v in coeff]
    require('complete primitive circuit', min(coeff) > 0 and gcd(*coeff) == 1)
    beta = [0] * (h + 1)
    for j, z in zip(support, coeff):
        m, d = tags[j]
        for i in range(d + 1):
            beta[h + 1 - m - d + i] += z * (-1) ** i * comb(d, i)
    g = gcd(*beta)
    require('nonzero positive projection', g > 0)
    beta = [v // g for v in beta]
    require(
        'full contact',
        all(
            (
                sum((beta[i] * e[k - i] for i in range(h + 1))) == 0
                for k in range(h + 1, h + K + 1)
            )
        ),
    )
    q, p = pt.qp(beta, e, h, a, b)
    P = pt.price(beta, q, xi, a, b, M, h, K)
    require('positive real projection', q > 0)
    mass = sum(coeff)
    delta = F(min(coeff), mass)
    paid_bound = 1 + F(mass, 2) * (1 + 1 / delta)
    require('complete circuit mass and margin', mass <= paid_bound)
    rec.update(
        status='face',
        support=len(support),
        orders=sorted({tags[j][1] for j in support}),
        representation_content=1,
        projection_content=str(g),
        circuit_mass=str(mass),
        margin=str(delta),
        paid_rounding_bound=str(paid_bound),
        price_log=log(P.numerator) - log(P.denominator),
        primitive_beta=beta,
    )
    if C:
        S = sum((beta[i] * C.ys[h + 1 - i] for i in range(h + 1)))
        require('original-source charge', S > 0 and S % b**K == 0 and (P >= F(S, b**K)))
        rec.update(charge=str(S // b**K), price=str(P))
    return rec


def emit(rec):
    print(json.dumps(rec), flush=True)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'universal'
    rng = random.Random(11084)
    if mode == 'universal':
        for K in (1, 2, 3, 4, 8, 16):
            h = 2 * K
            words = (
                list(product((0, 1), repeat=h + K + 1))
                if K <= 3
                else [[rng.randrange(2) for _ in range(h + K + 1)] for _ in range(100)]
            )
            stats = {}
            for w in words:
                rec = solve(w, h, K, eligible=False)
                stats[rec['status']] = stats.get(rec['status'], 0) + 1
                if rec['status'] == 'separator':
                    emit(
                        dict(
                            name='unrestricted_all_orders_counterexample',
                            word=list(w),
                            **rec,
                        )
                    )
                    break
            emit(dict(K=K, status_counts=stats))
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
            ('literal_9', 61132856, 9, 8, 1, 8, [(4, 3)]),
            ('literal_2187', 1701280529502199655554463744, 2187, 2048, 1, 8, [(4, 3)]),
        ]
        for name, y, a, b, M, guard, cuts in specs:
            ys, e = orbit(y, a, b, M, guard)
            require('unchanged source guard', len(e) == guard)
            x = F(b, a)
            xi = (
                y
                + F(M, a) * sum((v * x**j for j, v in enumerate(e)))
                + F(M, a - b) * x**guard
            )
            C = Case(name, e, ys, a, b, M, xi)
            for h, K in cuts:
                rec = solve(e, h, K, a, b, M, C, objective=1)
                emit(dict(name=name, **rec))
    elif mode == 'formal':
        for K in (20, 40, 80):
            words = {
                'square': [isqrt(n + 2) - isqrt(n + 1) for n in range(3 * K + 1)],
                'random': [rng.randrange(2) for _ in range(3 * K + 1)],
                'thue_morse': [n.bit_count() % 2 for n in range(3 * K + 1)],
            }
            for name, w in words.items():
                for a, b, M in ((243, 128, 115), (9, 8, 1), (2187, 2048, 1)):
                    rec = solve(w, 2 * K, K, a, b, M, objective=1)
                    emit(dict(name=name, a=a, b=b, M=M, **rec))


if __name__ == '__main__':
    main()
