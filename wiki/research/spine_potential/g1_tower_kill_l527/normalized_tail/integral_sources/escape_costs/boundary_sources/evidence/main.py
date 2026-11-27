"""Literal binary telescoping at Z=1, with a fully paid extra source restriction.

Only the boundary value Phi_2(1)=-1 is universal. Higher zero jets of
A+B are deliberately imposed constraints, not asserted jets of Phi.
"""

import json
import sys
from math import comb, gcd
from fractions import Fraction
from pathlib import Path
from flint import fmpz_mat, fmpz_poly
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'evidence/util'))
sys.path.insert(0, str(HERE.parents[1] / 'evidence/util'))
from checks import CHECKER, require
from prefix_filter import source, rowlist
from degree_update import weighted_graph
from source import conv, reset_source, orbit_source, pair_record, v2, source_rule


def setup(kind, count):
    if kind == 'ramp4':
        c = reset_source('ramp', 4, 1, count)
        return (c, (0, 0, 1, [0], None), 1)
    if kind == 'persistent':
        c = reset_source('persistent', 4, 2, count)
        return (c, (0, 0, 2, [0], None), 1)
    if kind == 'seed27_cut26':
        c, pre = source('seed27', 26, count)
        return (c, pre, 1)
    if kind in ('seed7', 'seed837799', 'cycle1'):
        seed = {'seed7': 7, 'seed837799': 837799, 'cycle1': 1}[kind]
        d = v2(seed + 1)
        return (
            orbit_source(seed, count + d)[d : d + count],
            (0, 0, d, [0], seed + 1),
            1,
        )
    if kind == 'minuscycle':
        c = [0] * count
        for j in range((count + 1) // 2):
            c[2 * j] = 2**j
        return (c, (0, 0, 2, [0], 4), -1)
    raise ValueError(kind)


def kernel(c, D, L, K):
    rows = [[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)]
    rows += [
        [
            comb(i, r) + sum((comb(n, r) * c[n - i] for n in range(max(i, r), D + 1)))
            for i in range(D + 1)
        ]
        for r in range(K)
    ]
    C = fmpz_mat(rows).transpose()
    H, U = C.hnf(transform=True)
    require(
        U * C == H and abs(int(U.det())) == 1,
        'Exact boundary source check: U * C == H and abs(int(U.det())) == 1',
    )
    inds = [i for i in range(D + 1) if not any((H[i, j] for j in range(H.ncols())))]
    return fmpz_mat([[int(U[i, j]) for j in range(D + 1)] for i in inds])


def case(kind, D, K):
    L = 2 * D - K
    c, pre, sign = setup(kind, 5 * D + 200)
    source_rule(c)
    total = sum(c)
    require(
        total + 1 > 0 and total + 1 & total == 0,
        'Exact boundary source check: total + 1 > 0 and total + 1 & total == 0',
    )
    basis = kernel(c, D, L, K)
    for B in rowlist(basis):
        A = conv(B, c, D + 1)
        error = conv(B, c, L)
        require(
            not any(error[D + 1 :]),
            'Exact boundary source check: not any(error[D + 1:])',
        )
        if K:
            boundary = fmpz_poly(A) + fmpz_poly(B)
            divisor = fmpz_poly([1, -1]) ** K
            require(
                not boundary % divisor,
                'Exact boundary source check: not boundary % divisor',
            )
            quotient = boundary // divisor
            require(
                quotient.degree() <= D - K,
                'Exact boundary source check: quotient.degree() <= D - K',
            )
            phi1 = c[:L]
            phi1[0] += 1
            psi = conv(phi1, [comb(j + K - 1, K - 1) for j in range(L)], L)
            gauged = conv(B, psi, L)
            require(
                all((gauged[j] == int(quotient[j]) for j in range(L))),
                'Exact boundary source check: all((gauged[j] == int(quotient[j]) for j in range(L)))',
            )
            norm = lambda poly, degree: sum(
                (
                    abs(int(poly[j])) * 2**j * 3 ** (degree - j)
                    for j in range(degree + 1)
                )
            )
            require(
                norm(quotient, D - K)
                <= norm(boundary, D)
                <= 5**K * norm(quotient, D - K),
                'Exact boundary source check: norm(quotient, D - K) <= norm(boundary, D) <= 5 ** K * norm(quotient, D - K)',
            )
        o, e, d, Fpre, Y = pre
        require(
            sum(Fpre) == 2**e - 1,
            'Exact boundary source check: sum(Fpre) == 2 ** e - 1',
        )
        original = conv(B, Fpre, D + o + d + 1)
        for j, a in enumerate(A):
            original[o + d + j] += 2**e * a
        require(
            sum(original) + sum(B) == 2**e * (sum(A) + sum(B)),
            'Exact boundary source check: sum(original) + sum(B) == 2 ** e * (sum(A) + sum(B))',
        )
    G = weighted_graph(basis, c, D, pre)
    red, U = G.lll(transform=True)
    require(
        U * G == red and abs(int(U.det())) == 1,
        'Exact boundary source check: U * G == red and abs(int(U.det())) == 1',
    )
    records = []
    actual_roots = 0
    for B in rowlist(U * basis):
        safe = pre if sign == 1 else (*pre[:-1], None)
        rec = pair_record(B, c, D, L, pre[2], safe)
        if not rec['zero_image']:
            records.append(rec)
            if pre[-1] is not None:
                u, v = rec['image']
                value = u * pre[-1] + sign * v
                if value:
                    require(
                        v2(value) >= rec['V'],
                        "Exact boundary source check: v2(value) >= rec['V']",
                    )
                    require(
                        Fraction(2) ** rec['V'] * int(rec['gcd'])
                        <= max(1, pre[-1]) * int(rec['raw_cost']),
                        "Exact boundary source check: Fraction(2) ** rec['V'] * int(rec['gcd']) <= max(1, pre[-1]) * int(rec['raw_cost'])",
                    )
                else:
                    actual_roots += 1
    chosen = []
    for r in sorted(records, key=lambda r: -r['paid_margin']):
        if (
            not chosen
            or r['image'][0] * chosen[0]['image'][1]
            != r['image'][1] * chosen[0]['image'][0]
        ):
            chosen.append(r)
        if len(chosen) == 2:
            break
    return dict(
        kind=kind,
        D=D,
        L=L,
        K=K,
        source_rank=basis.nrows(),
        image_rank=len(chosen),
        pair_margin=min((r['paid_margin'] for r in chosen))
        if len(chosen) == 2
        else None,
        best_margin=max((r['paid_margin'] for r in records), default=None),
        selected_margins=[r['paid_margin'] for r in chosen],
        actual_root_rows=actual_roots,
        zero_rows=basis.nrows() - len(records),
    )


def run(quick):
    for kind in (
        'ramp4',
        'persistent',
        'seed7',
        'seed837799',
        'seed27_cut26',
        'cycle1',
        'minuscycle',
    ):
        for D in (
            (12, 20)
            if quick or kind not in ('ramp4', 'persistent')
            else (12, 20, 32, 48)
        ):
            for K in sorted(set((0, 1, 2, D // 4, D // 2, 3 * D // 4, D - 1))):
                print(json.dumps(case(kind, D, K)), flush=True)
    for D in (12, 20):
        c = [0] * (5 * D + 200)
        for j in range((len(c) + 1) // 2):
            c[2 * j] = 7 * 8**j
        for K in (0, D // 4, D - 1):
            L = 2 * D - K
            basis = kernel(c, D, L, K)
            roots = nonroots = 0
            for B in rowlist(basis):
                A = conv(B, c, D + 1)
                w = [2**j * 5 ** (D - j) for j in range(D + 1)]
                a = sum((x * y for x, y in zip(A, w)))
                b = sum((x * y for x, y in zip(B, w)))
                u, v = (25 * b, 4 * a)
                if not u and (not v):
                    continue
                value = 4 * u + v
                err = conv(B, c, len(c))
                cost = 25 * sum((abs(x) * y for x, y in zip(B, w))) + 4 * sum(
                    (abs(x) * y for x, y in zip(A, w))
                )
                if value:
                    precision = 2 + min(
                        (j + v2(err[j]) for j in range(L, len(c)) if err[j])
                    )
                    nonroots += 1
                    require(
                        v2(value) >= precision and 2**precision <= 4 * cost,
                        'Exact boundary source check: v2(value) >= precision and 2 ** precision <= 4 * cost',
                    )
                else:
                    roots += 1
            print(
                json.dumps(
                    dict(
                        kind='five_cycle',
                        D=D,
                        L=L,
                        K=K,
                        source_rank=basis.nrows(),
                        actual_root_rows=roots,
                        nonzero_actual_rows=nonroots,
                    )
                ),
                flush=True,
            )


def main():
    args = evidence_parser(__doc__).parse_args()
    run(args.quick)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
