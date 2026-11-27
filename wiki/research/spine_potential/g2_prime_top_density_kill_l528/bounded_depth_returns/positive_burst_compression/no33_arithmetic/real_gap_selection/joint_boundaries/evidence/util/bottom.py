"""Even-column bottom pivots; exhaustive local checks and cheap formal jets."""

from __future__ import annotations

from core import phi_bits, require
from flint import ctx, fmpz_mat

ctx.threads = 1


def bottom(n, bits):
    ph = phi_bits(n, bits)
    o = [(4 * n * n - k * k + 3) // 4 for k in range(2 * n + 1)]
    b = [[o[k] + ph[i - k] for k in range(2 * n + 1)] for i in range(1, n + 1)]
    b = [[v - min(r) for v in r] for r in b]
    theta = [[int(v == 0) for v in r] for r in b]
    ev = list(range(2, 2 * n + 1, 2))
    fr = [k for k in range(2 * n + 1) if k not in ev]
    A0 = fmpz_mat([[row[k] for k in ev] for row in theta])
    require(A0.det() == 1, 'Exact check: A0.det() == 1')
    for i in range(n - 1):
        require(
            A0[i, i + 1] * A0[i + 1, i] == 0,
            'Exact check: A0[i, i + 1] * A0[i + 1, i] == 0',
        )
    beta = [0]
    for i in range(n - 1):
        beta.append(beta[-1] + b[i + 1][ev[i]] - b[i][ev[i + 1]])
    for i in range(n):
        for j in range(n):
            r = abs(j - i)
            v = 2 * b[i][ev[j]] + beta[j] - beta[i]
            lower = 0 if r == 0 else 1 if r == 1 else 5 if r == 2 else 2 * r * (r - 2)
            require(v >= lower, (n, i, j, v, lower))
    return (o, b, ev, fr, A0)


def formal(n, bits, L):
    o, b, ev, fr, A0 = bottom(n, bits)
    inv = A0.inv()
    require(
        inv.denominator() == 1 if hasattr(inv, 'denominator') else True,
        "Exact check: inv.denominator() == 1 if hasattr(inv, 'denominator') else True",
    )
    allout = []
    for f in fr:
        u = [[0] * (L + 1) for _ in range(2 * n + 1)]
        u[f][0] = 1
        for j in range(L + 1):
            rhs = []
            for row in b:
                v = 0
                for k, e in enumerate(row):
                    if e <= j and (k in fr or e):
                        v -= u[k][j - e]
                rhs.append(v)
            for p, k in enumerate(ev):
                u[k][j] = int(sum(inv[p, i] * rhs[i] for i in range(n)))
        require(
            all(
                sum((u[k][j - e] for k, e in enumerate(row) if e <= j)) == 0
                for row in b
                for j in range(L + 1)
            ),
            'Exact check: all((sum((u[k][j - e] for k, e in enumerate(row) if e <= j)) == 0 for row in b for j in range(L + 1)))',
        )
        allout.append(u)
    residual = []
    for u in allout:
        vals = []
        for row in b:
            conv = [0] * (L + max(row) + 1)
            for k, e in enumerate(row):
                for j, a in enumerate(u[k]):
                    conv[e + j] += a
            vals.extend((j for j, a in enumerate(conv) if a))
        residual.append(min(vals) if vals else None)
    H = max(sum(abs(c) for c in p) for u in allout for p in u)
    require(4 * 16 ** (n + L) >= H, 'Exact check: H <= 4 * 16 ** (n + L)')
    return (H, max(abs(c) for u in allout for p in u for c in p), residual)
