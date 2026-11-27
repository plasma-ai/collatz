"""Exact index and Taylor-weight diagnostics; no cofinal inference."""

from __future__ import annotations

import json
import math
import time

from flint import fmpq_mat, fmpz_mat

from .centered import extension
from .centered_packets import G, S, least
from .core import bank, vp
from .exact import require
from .rectangular import hermite_basis


def run(n, a=3, eta=1):
    start = time.monotonic()
    shifts = sorted({c + 10 * s for c in (0, -n, -2 * n, -3 * n) for s in range(n + 1)})
    A, B = extension(min(shifts), max(shifts) + 11 * n, a, eta)
    gen = []
    for z in shifts:
        am = fmpq_mat([[A[z + i + 10 * j] for j in range(n)] for i in range(n)])
        bm = fmpq_mat([[B[z + i + 10 * j] for j in range(n)] for i in range(n)])
        f = (-am.solve(bm)).charpoly()
        den = math.lcm(*(int(c.q) for c in f))
        co = [int(c * den) for c in f]
        ct = math.gcd(*co)
        co = [c // ct for c in co]
        ad = am.det()
        ad2 = vp(ad.p, 2) - vp(ad.q, 2)
        require(
            ad2 == 10 * n - sum(S(z + 11 * i) + G(z + 11 * i) for i in range(n)),
            'Exact obligation: ad2 == 10 * n - sum((S(z + 11 * i) + G(z + 11 * i) for i in range(n)))',
        )
        trop, ways, _ = least(n, z)
        gen.append((co, trop - ad2 + vp(co[-1], 2)))
    K = max((v for c, v in gen))
    rows = [[x << K - v for x in co] for co, v in gen]
    H = fmpz_mat(hermite_basis(rows))
    det = abs(int(H.det()))
    d2 = vp(det, 2)
    da = vp(det, a)
    rest = det // (2**d2 * a**da)
    prec = K + 1024
    rho = bank(a, eta, 10, prec)
    mod = 1 << prec
    taylor = []
    for j in range(n + 1):
        vals = [
            sum(
                math.comb(k, j) * row[k] * pow(rho, k - j, mod) for k in range(j, n + 1)
            )
            % mod
            for row in rows
        ]
        taylor.append(min(vp(x, 2) if x else prec for x in vals))
    require(d2 >= sum(taylor), 'Exact obligation: d2 >= sum(taylor)')
    red, transform = H.lll(transform=True)
    require(
        transform * H == red and abs(int(transform.det())) == 1,
        'Exact obligation: transform * H == red and abs(int(transform.det())) == 1',
    )
    norms = [
        sum(abs(int(red[i, j])) for j in range(n + 1)).bit_length()
        for i in range(n + 1)
    ]
    rec = dict(
        n=n,
        a=a,
        eta=eta,
        K=K,
        det_bits=det.bit_length(),
        v2det=d2,
        va_det=da,
        odd_rest_bits=rest.bit_length(),
        taylor_min=taylor,
        taylor_sum=sum(taylor),
        dyadic_excess=d2 - sum(taylor),
        mean_det_bits=round(math.log2(det) / (n + 1), 2),
        norms=norms,
        seconds=round(time.monotonic() - start, 2),
    )
    print(json.dumps(rec), flush=True)
    return rec
