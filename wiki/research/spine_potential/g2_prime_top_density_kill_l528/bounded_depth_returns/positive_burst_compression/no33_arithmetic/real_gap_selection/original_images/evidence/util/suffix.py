"""Exact suffix barriers with optimal monomial-head order and paid repairs."""

from __future__ import annotations

import json
from fractions import Fraction

from model import P, Pricer, fmpz_mat, l1, phi_bits, poly_kernel_ok, window_ok
from core import words
from core import require
from constant_blocks import family


def check(n, r, fixed=False):
    require(1 <= r <= n - 2, "suffix length range")
    bits = [int(9 * n - r <= j < 9 * n) for j in range(9 * n + 2)]
    if fixed:
        require(n >= 4 and n & (n - 1) == 0 and r == n - 2, "fixed-word orders")
        bits = [0] * (9 * n + 2)
        m = 4
        while 8 * m + 2 < len(bits):
            for j in range(8 * m + 2, min(9 * m, len(bits))):
                bits[j] = 1
            m *= 2
    ph, ph0 = phi_bits(n, bits), phi_bits(n, words(n, "zero"))
    T = fmpz_mat(
        [[(-1) ** ph[i - k] for k in range(2 * n + 1)] for i in range(1, n + 1)]
    )
    require(T.rank() == r + 2, "full minus-one rank")
    for h in range(r):
        later = fmpz_mat([[T[i, k] for k in range(h + 1, 2 * n + 1)] for i in range(n)])
        withhead = fmpz_mat([[T[i, k] for k in range(h, 2 * n + 1)] for i in range(n)])
        require(
            withhead.rank() == later.rank() + 1,
            "each pre-suffix head blocked at minus one",
        )
    require(
        all(
            ph[i - k] == ph0[i - k]
            for i in range(1, n + 1)
            for k in range(r, 2 * n + 1)
        ),
        "unchanged zero-word tail columns",
    )
    G = family(n, 0, 0, count=n + 1)
    for j, R in enumerate(G):
        require(
            poly_kernel_ok(n, ph0, R) and window_ok(n, 0, R),
            "zero-word Gaussian basis rows",
        )
        require(
            R[j] == P([0] * (n * n) + [1]) and all(not p for p in R[:j]),
            "triangular monomial heads",
        )
        require(
            max(
                p.degree() - (4 * n * n + 4 * n * k - 3 * k * k) // 4
                for k, p in enumerate(R)
                if p
            )
            == -j * (n - j),
            "shifted Gaussian degree",
        )
        for ell in range(n + 1):
            require(
                int(R[2 * ell][n * n - ell * ell]) == ((-1) ** j if j == ell else 0),
                "unimodular even bottom jets",
            )
    rows = [G[r], G[r + 1]]
    pr = Pricer(n, 0, bits)
    pairs = [pr.profile_pair(R) for R in rows]
    require(
        pairs[0][0] * pairs[1][1] - pairs[0][1] * pairs[1][0] != 0,
        "two independent complete original images",
    )
    data = []
    for j, R in zip((r, r + 1), rows):
        require(
            poly_kernel_ok(n, ph, R) and window_ok(n, 0, R),
            "unchanged suffix repair equations and windows",
        )
        H = l1(R)
        rv = pr.rv(R, 3, max(p.degree() for p in R))
        tau = Fraction(2 ** (24 * n + 7), 3 ** (16 * n + 5))
        cone = sum(abs(a) * tau ** (k - j) for k, a in enumerate(rv) if k > j) / abs(
            rv[j]
        )
        eta = tau * Fraction(9, 8) ** j
        require(
            cone <= (1 + eta) ** n - 1 < Fraction(1, 2),
            "weighted actual-order real cone",
        )
        A, B = pr.profile_pair(R)
        require(
            B and abs(A) < 6 * abs(B) and H <= 2**n,
            "source separation and full lift cost",
        )
        strict3, strict5 = pr.native(R, 3)[2], pr.native(R, 5)[2]
        require(
            strict3 > 0 and strict5 < 0,
            "native controls after full denominator payment",
        )
        rowdata = dict(
            H=H,
            head_excess=j * j // 4,
            cone=float(cone),
            strict3=strict3,
            strict5=strict5,
        )
        data.append(rowdata)
    print(
        json.dumps(
            dict(
                n=n,
                r=r,
                fixed=fixed,
                minimum_monomial_head_excess=r * r // 4,
                rank_minus_one=r + 2,
                rows=data,
            )
        ),
        flush=True,
    )
