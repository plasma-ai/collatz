"""Exact profile-body repairs of both one-bit edge obstructions."""

from __future__ import annotations

from core import degree, evaluate, mono, phi_bits, poly_kernel_ok, require
from flint import ctx, fmpz_mat, fmpz_poly as P, nmod_mat
from periodic import original_columns

ctx.threads = 1
Z = P([])
ONE = P([1])


def gauss(n):
    g = [ONE]
    for a in range(1, n + 1):
        g = [
            (g[b] if b < len(g) else Z) + (mono(a - b) * g[b - 1] if b else Z)
            for b in range(a + 1)
        ]
    return g


def repair(n, mode):
    g = n * (n - 1) // 2 - 1
    G = gauss(n)
    G1 = gauss(n - 1)
    Dp = ONE
    for h in range(2, n):
        Dp *= ONE - mono(h)
    basis = []
    for j in range(n + 1):
        basis.append(
            [
                (-1) ** (k - j) * mono(n * (n - j) + j * (j + n - k)) * G[k - j]
                if j <= k <= j + n
                else Z
                for k in range(2 * n + 1)
            ]
        )
    if mode == 'left':
        U = [
            (-1) ** (k - n) * mono((n - 1) * (2 * n - 1 - k)) * G1[k - n]
            if n <= k <= 2 * n - 1
            else Z
            for k in range(2 * n + 1)
        ]
        s = (n * n + 3 * n - 4) // 2
        W = [Dp * b - (-1) ** n * mono(s) * u for b, u in zip(basis[-1], U)]
        rows = basis[:-1] + [W]
        t = g
        pos = 6 * n + 1
    else:
        U = [
            (-1) ** (k - 1) * mono(n - k) * G1[k - 1] if 1 <= k <= n else Z
            for k in range(2 * n + 1)
        ]
        W = [
            Dp * b + (-1) ** (n - 1) * mono(n * n + n * (n - 1) // 2) * u
            for b, u in zip(basis[0], U)
        ]
        rows = [W] + basis[1:]
        t = g + 1
        pos = 9 * n - 1
    bits = [int(j == pos) for j in range(9 * n + 2)]
    ph = phi_bits(n, bits)
    require(
        all(poly_kernel_ok(n, ph, R) for R in rows),
        'Exact check: all((poly_kernel_ok(n, ph, R) for R in rows))',
    )
    for R in rows:
        for k, p in enumerate(R):
            lo = (4 * n * n - k * k + 3) // 4
            hi = (4 * n * n + 4 * n * k - 3 * k * k) // 4 + t
            require(
                all(p[j] == 0 for j in range(lo)) and p.degree() <= hi,
                (n, mode, k, p.degree(), hi),
            )
    vals = [evaluate(R) for R in rows]
    require(
        fmpz_mat(vals).rank() == n + 1, 'Exact check: fmpz_mat(vals).rank() == n + 1'
    )
    jets = [
        [int(R[k][(4 * n * n - k * k + 3) // 4]) for k in range(2 * n + 1)]
        for R in rows
    ]
    ht = max(sum(abs(int(a)) for a in p.coeffs()) for R in rows for p in R)
    require(ht <= 2 ** (2 * n - 1), 'Exact check: ht <= 2 ** (2 * n - 1)')
    out = dict(
        n=n,
        mode=mode,
        t=t,
        point_rank=n + 1,
        jet_rank2=nmod_mat(jets, 2).rank(),
        max_l1=ht,
        coarse_l1_bound_bits=2 * n - 1,
    )
    E, V, Ac, Bc = original_columns(n, 8 * n, 2 * n, bits)
    pairs = []
    surpl = []
    for R, rv in zip(rows, vals):
        D = degree(R)
        A = sum(rv[k] * Ac[k] for k in range(2 * n + 1))
        B = sum(rv[k] * Bc[k] for k in range(2 * n + 1))
        removed = 2 * D - 2 * t
        if removed >= 0:
            fac = 3**removed
            require(A % fac == B % fac == 0, 'Exact check: A % fac == B % fac == 0')
            A //= fac
            B //= fac
        else:
            A *= 3 ** (-removed)
            B *= 3 ** (-removed)
        pairs.append([A, B])
        surpl.append(V + 3 * n * (n - 1) // 2 - max(abs(A), abs(B)).bit_length())
    require(fmpz_mat(pairs).rank() == 2, 'Exact check: fmpz_mat(pairs).rank() == 2')
    out.update(pair_rank=2, min_strict_surplus=min(surpl))
    return out
