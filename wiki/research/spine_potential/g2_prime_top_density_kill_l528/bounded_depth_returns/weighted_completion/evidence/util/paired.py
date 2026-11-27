"""Finite modular-selection, first-defect and weighted-deflation checks."""

import itertools
import math
import random
from fractions import Fraction
from flint import fmpz_mat
from .common import kernel, divide_source, rank_mod, need, P, Q, R


def modular():
    admitted = {5: 0, 23: 0}
    cases = 0
    for m in range(1, 5):
        n = m + 1
        for bits in itertools.product((0, 1), repeat=m + n):
            K, _ = kernel(bits, m, n)
            H = [[bits[i + j] for j in range(m + 1)] for i in range(n)]
            for prime in (5, 23):
                if all(((g[-1] - 9 * sum(g[:-1])) % prime == 0 for g in K)):
                    admitted[prime] += 1
                    need(rank_mod(H, prime) < m + 1, "modular row-space implication")
            cases += 1
    return dict(cases=cases, admitted=admitted)


def deflation():
    rng = random.Random(4353)
    bits = [rng.randrange(2) for _ in range(160)]
    records = []
    for m, n, k in ((8, 20, 1), (8, 20, 2), (16, 40, 3), (16, 40, 5)):
        K, _ = kernel(bits, m + k, n - k)
        beta = K[0][:-1]
        tb = K[0][-1]
        gam = beta[:]
        for _ in range(k):
            g2 = [0] * (len(gam) + 1)
            for j, x in enumerate(gam):
                g2[j] -= P * x
                g2[j + 1] += Q * x
            gam = g2
        tg = (-R) ** k * tb
        need(
            all(
                (
                    sum((g * bits[i + j] for i, g in enumerate(gam))) == tg
                    for j in range(m)
                )
            ),
            "source columns",
        )
        need(2 * sum(map(abs, gam)) < Q**m, "deflation height premise")
        g = gam[:]
        t = tg
        for j in range(k):
            g = divide_source(g)
            need(g is not None and t % R == 0, "integral quotient")
            t //= -R
            need(
                all(
                    (
                        sum((c * bits[i + s] for i, c in enumerate(g))) == t
                        for s in range(m + j + 1)
                    )
                ),
                "extra column",
            )
        need(g == beta and t == tb, "quotient recovery")
        wg = sum((abs(x) * Fraction(P, Q) ** j for j, x in enumerate(gam)))
        wb = sum((abs(x) * Fraction(P, Q) ** j for j, x in enumerate(beta)))
        factor = Fraction(math.comb(n, k), P**k)
        need(wb <= factor * wg, "weighted binomial bound")
        records.append(
            dict(
                m=m,
                n=n,
                k=k,
                ratio=float(wb / wg),
                bound=float(factor),
                precision_before=m + n,
                precision_after=m + k + n - k,
            )
        )
    return records


def hankel():
    checks = 0
    rng = random.Random(4354)
    tapes = [[rng.randrange(2) for _ in range(40)] for _ in range(20)]
    tapes += [[0] * j + [1] + [0] * 40 for j in range(1, 8)]
    tapes += [[1, 0, 0, 1, 1] * 7 + [0, 1, 1, 0, 0]]
    for a in tapes:
        for h in range(1, 7):
            H = fmpz_mat([[a[i + j] for j in range(h)] for i in range(h)])
            D = int(H.det())
            if not D:
                continue
            c = H.solve(fmpz_mat([[a[i + h]] for i in range(h)]))
            residual = [
                a[j + h] - sum((c[k, 0] * a[j + k] for k in range(h)))
                for j in range(len(a) - h)
            ]
            need(all((x == 0 for x in residual[:h])), "initial interpolation")
            J = next((j for j in range(h, len(residual)) if residual[j]), None)
            if J is None or 2 * J >= len(a):
                continue
            actual = fmpz_mat(
                [[a[i + j] for j in range(J + 1)] for i in range(J + 1)]
            ).det()
            predicted = (
                (-1) ** ((J - h) * (J - h + 1) // 2) * D * residual[J] ** (J - h + 1)
            )
            need(actual == predicted and actual != 0, "first-defect identity")
            checks += 1
    return checks
