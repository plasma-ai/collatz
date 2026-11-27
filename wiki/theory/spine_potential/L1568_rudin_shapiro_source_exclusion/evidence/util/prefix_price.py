"""Exact first tests of a finite-defect repair and its literal-prefix price."""

from fractions import Fraction as F
from math import log2
from .rs_basis import basis, rs
from . import rs_check as ck


def main():
    B = basis(12)
    Q = B['rows']
    Q[1] = [p[1:] for p in Q[1]]
    degrees = [3, 3, 5]
    report = []
    for p, q in [(3, 2), (9, 8), (243, 128), (2187, 2048)]:
        beta = F(q, p)
        c = p - q
        for n in range(4):
            t = 2**n
            N = 11 * t
            W = beta**t
            A = ck.Aiter(beta, n)
            P = [[ck.val(poly, W) for poly in row] for row in Q]
            for last in sorted(set([0, t - 1, t, 2 * t, N - 1])):
                for dense in [False, True]:
                    actual = [
                        rs(j) * (-1 if (j <= last if dense else j == last) else 1)
                        for j in range(N)
                    ]
                    diff = [actual[j] - rs(j) for j in range(N)]
                    correction = sum(d * beta**j for j, d in enumerate(diff))
                    for sign in [-1, 1]:
                        e = [(1 + sign * r) // 2 for r in actual]
                        y = ck.source(p, q, e)
                        states = ck.trajectory(p, q, e, y)
                        h = ck.matmul([[p * (2 * y + 1), sign * c, 0]], A)[0]
                        h[0] += sign * c * correction
                        ds = []
                        for omit in range(3):
                            kept = [j for j in range(3) if j != omit]
                            d = ck.det([h] + [P[j] for j in kept])
                            D = max(last, t - 1) + t * sum(degrees[j] for j in kept)
                            Z = p**D * d
                            ck.check(Z.denominator == 1, 'defect joint denominator')
                            if Z:
                                ck.check(
                                    ck.v2(Z) >= N * ck.v2(q), 'defect full contact'
                                )
                                ck.check(
                                    abs(Z)
                                    <= 2240
                                    * (abs(y) + 1)
                                    * p ** (max(last, t - 1) + 8 * t + 1),
                                    'defect whole price',
                                )
                            ds.append(bool(d))
                        ck.check(any(ds), 'defect nonzero source direction')
                        ck.check(
                            q**N
                            <= 2240
                            * (abs(y) + 1)
                            * p ** (max(last, t - 1) + 8 * t + 1),
                            'defect finite bill',
                        )
                    report.append(
                        dict(
                            p=p,
                            q=q,
                            n=n,
                            last=last,
                            dense=dense,
                            surplus_bits=N * log2(q)
                            - (max(last, t - 1) + 8 * t + 1) * log2(p),
                        )
                    )
            ck.check(
                q**N < p ** (N + 8 * t), 'literal full-prefix price strictly loses'
            )
    # No claim about a general cofactor-normalized method: this is the raw,
    # coefficient-blind all-row accounting, with no common-X credit.
    ceilings = []
    for p, q in [(3, 2), (9, 8), (243, 128), (2187, 2048)]:
        r = 2
        while q**r > p ** (r - 1):
            r += 1
        ck.check(
            q**r <= p ** (r - 1) and q ** (r - 1) > p ** (r - 2),
            'exact dimension ceiling',
        )
        ceilings.append(dict(p=p, q=q, first_failed_rank=r))
    return dict(
        checks=ck.CHECKS,
        defect_tests=len(report),
        uncredited_dimension_ceiling=ceilings,
    )
