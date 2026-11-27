"""Full field rank and an affordable height do not force full original point rank."""

from __future__ import annotations

import json

from core import evaluate, phi_bits, poly_kernel_ok, require, words
from flint import fmpz_mat, fmpz_poly as P, nmod_mat
from profile_body import body


def run():
    n = 4
    bits = words(n, 'tm')
    ph = phi_bits(n, bits)
    rows, _ = body(n, bits, 1)
    sel = []
    pts = []
    for R in rows:
        v = evaluate(R)
        if fmpz_mat(pts + [v]).rank() > len(pts):
            sel.append(R)
            pts.append(v)
        if len(sel) == n + 1:
            break
    f = P([-8, 9])
    bad = [sel[0]] + [[a + f * b for a, b in zip(sel[0], R)] for R in sel[1:]]
    require(
        all(poly_kernel_ok(n, ph, R) for R in bad),
        'Exact check: all((poly_kernel_ok(n, ph, R) for R in bad))',
    )
    require(
        fmpz_mat([evaluate(R) for R in bad]).rank() == 1,
        'Exact check: fmpz_mat([evaluate(R) for R in bad]).rank() == 1',
    )
    require(
        nmod_mat([[int(p(2)) % (2**61 - 1) for p in R] for R in bad], 2**61 - 1).rank()
        == n + 1,
        'Exact check: nmod_mat([[int(p(2)) % (2 ** 61 - 1) for p in R] for R in bad], 2 ** 61 - 1).rank() == n + 1',
    )
    for R in bad:
        for k, p in enumerate(R):
            lo = (4 * n * n - k * k + 3) // 4
            hi = (4 * n * n + 4 * n * k - 3 * k * k) // 4 + 2
            require(
                all(p[j] == 0 for j in range(lo)) and p.degree() <= hi,
                'Exact check: all((p[j] == 0 for j in range(lo))) and p.degree() <= hi',
            )
    H = max(sum(abs(int(a)) for a in p.coeffs()) for R in bad for p in R)
    E = 68 * n * n + 46 * n
    V = 120 * n * n + 75 * n + 7
    Hb = 5 * H * 8 ** (n * n) * 3 ** (E + 4 - 2 * n * n)
    surplus = V + 3 * n * (n - 1) // 2 - Hb.bit_length()
    require(surplus == 216 and H == 121, 'Exact paid profile mask')
    recovered = [bad[0]]
    for R in bad[1:]:
        W = []
        for a, b in zip(R, bad[0]):
            q, rem = divmod(a - b, f)
            require(not rem, 'Exact check: not rem')
            W.append(q)
        recovered.append(W)
    require(recovered == sel, 'Exact check: recovered == sel')
    print(
        json.dumps(
            dict(
                n=n,
                name='tm',
                input_slack=1,
                masked_slack=2,
                field_rank=5,
                point_rank=1,
                coefficient_l1=H,
                strict_uniform_surplus=surplus,
                exact_subtraction_division_repair=True,
            )
        )
    )
