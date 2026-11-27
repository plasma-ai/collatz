"""Reconstruct complete rank-55 quotient metrics and rational minimum bounds."""

from __future__ import annotations

import json
import math
import time
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz_mat

from util import scalar_common as C
from util.asymmetric_quotient import run as construct
from util.odd_descent import parity_block

ASSETS = Path(__file__).resolve().parent.parent / 'assets/taylor_quotient'


def need(ok, why):
    if not ok:
        raise ValueError(why)


def logq(x):
    x = fmpq(x)
    return math.log2(abs(int(x.p))) - math.log2(int(x.q))


def rows(M):
    return [[M[i, j] for j in range(M.ncols())] for i in range(M.nrows())]


def reduce_gram(G):
    r = G.nrows()
    den = math.lcm(*(int(x.q) for x in G.entries()))
    Z = fmpz_mat([[int(x * den) for x in row] for row in rows(G)])
    gg = math.gcd(*(int(x) for x in Z.entries()))
    Z = fmpz_mat([[int(x) // gg for x in row] for row in rows(Z)])
    total = fmpz_mat(r, r, [int(i == j) for i in range(r) for j in range(r)])
    for it in range(8):
        bits = max(abs(int(x)).bit_length() for x in Z.entries())
        shift = max(0, bits - 768)
        approx = fmpz_mat(
            [
                [
                    (int(Z[i, j]) >> shift) + (r if shift and i == j else 0)
                    for j in range(r)
                ]
                for i in range(r)
            ]
        )
        red, T = approx.lll(transform=True, rep='gram', gram='approx')
        need(
            red == T * approx * T.transpose() and abs(T.det()) == 1,
            'exact Gram change of basis',
        )
        Z = T * Z * T.transpose()
        total = T * total
        print(
            json.dumps(
                dict(
                    stage='gram_pass',
                    pass_no=it,
                    diag_bits=[
                        min(int(Z[i, i]).bit_length() for i in range(r)),
                        max(int(Z[i, i]).bit_length() for i in range(r)),
                    ],
                )
            ),
            flush=True,
        )
        if (
            it
            and fmpz_mat(r, r, [int(i == j) for i in range(r) for j in range(r)]) == T
        ):
            break
    final = fmpq_mat(Z) * fmpq(gg, den)
    need(
        final == fmpq_mat(total) * G * fmpq_mat(total.transpose()),
        'original exact metric retained',
    )
    inv = final.inv()
    # This is a rigorous rational lower bound for every squared nonzero length.
    lower2 = 1 / sum((inv[i, i] for i in range(r)), fmpq(0))
    return final, total, lower2


def run(checker):
    held = json.loads((ASSETS / 'minimum_tests.json').read_text())
    need(
        [(r['h'], r['T']) for r in held] == [(12, 0), (12, 512), (18, 0), (18, 1024)],
        'complete geometry domain',
    )
    all_records = []
    for h, tests in ((12, (0, 512)), (18, (0, 1024))):
        start = time.monotonic()
        z = construct(h, 3, construction_only=True)
        R, B, den = z['R'], z['B'], z['den']
        physical = []
        for A, C0 in z['AC'][:3]:
            for e in range(20):
                physical.append(
                    [
                        int(C.project(C.mul(C.monomial(e), A))),
                        int(C.project(C.mul(C.monomial(e), C0))),
                    ]
                )
        outsq = fmpq_mat(R) * fmpq_mat(B) * fmpq_mat(physical) / den
        need(
            all(x.q == 1 for x in outsq.entries()), 'whole-source integral scalar image'
        )
        outs = [[int(x) for x in row] for row in rows(outsq)]
        G, U, _ = reduce_gram(z['Q'])
        outs = rows(U * fmpz_mat(outs))
        block, w = parity_block(h)
        prec = 20 * h * h + 4000
        bank = C.bank(3, 1, 10, prec)
        lam = [(int(u) * bank - int(v)) % (1 << prec) for u, v in outs]
        need(
            min((x & -x).bit_length() - 1 for x in lam if x) == w,
            'cofinal odd value present in quotient',
        )
        ell0 = logq(G.det()) / 110
        Omega = w - 1 - min(z['X'])
        base_threshold = (55 * ell0 - Omega) / 54
        for T in tests:
            H = fmpz_mat(55, 55, [int(i == j) for i in range(55) for j in range(55)])
            if T:
                vals = [(x >> w) % (1 << T) for x in lam]
                p = next(i for i, x in enumerate(vals) if x % 2)
                inv = pow(vals[p], -1, 1 << T)
                H[p, p] = 1 << T
                for i in range(55):
                    if i != p:
                        cc = (-vals[i] * inv) % (1 << T)
                        if cc > 1 << (T - 1):
                            cc -= 1 << T
                        H[i, p] = cc
                need(abs(H.det()) == 1 << T, 'complete extra-vanishing index')
                need(
                    all(
                        int(x) % (1 << T) == 0
                        for x in (H * fmpz_mat(55, 1, vals)).entries()
                    ),
                    'exact congruence',
                )
            GT = fmpq_mat(H) * G * fmpq_mat(H.transpose())
            reduced, V, lower2 = reduce_gram(GT)
            lower_exponent = math.floor(logq(lower2) / 2)
            while fmpq(2) ** (2 * lower_exponent) > lower2:
                lower_exponent -= 1
            out = dict(
                h=h,
                T=T,
                rank=55,
                Omega=Omega,
                ell=ell0,
                no_constant_threshold=base_threshold,
                mean=logq(reduced.det()) / 110,
                certified_lower_log=logq(lower2) / 2,
                lower_squared=[hex(int(lower2.p)), hex(int(lower2.q))],
                certified_first_minimum_exponent=lower_exponent,
                upper_last_log=max(logq(reduced[i, i]) / 2 for i in range(55)),
                seconds=time.monotonic() - start,
            )
            all_records.append(out)
            print(
                json.dumps({k: v for k, v in out.items() if k != 'lower_squared'}),
                flush=True,
            )
            target = next(
                x['certified_first_minimum_exponent']
                for x in held
                if (x['h'], x['T']) == (h, T)
            )
            need(
                lower2 >= fmpq(2) ** (2 * target),
                'fresh exact first-minimum certificate',
            )
            checker.check(
                f'h={h}, T={T}: full original quotient, congruence and rational minimum bound 2^{target}',
                True,
            )
