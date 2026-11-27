"""Exact original-seed columns and primitive-content reports for finite banks."""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
EVID = ROOT / (
    'wiki/research/spine_potential/g2_prime_top_density_kill_l528/'
    'bounded_depth_returns/weighted_completion/evidence'
)
sys.path.insert(0, str(EVID / 'util'))

from flint import fmpz_mat  # noqa: E402
from literal_orbits import levels, orbit, pd_times, prefix, v2  # noqa: E402


def need(c, msg):
    if not c:
        raise SystemExit('FAILED: ' + msg)


def Kc(s):
    """K_s = ceil(s log_3 2): least K with 3^K >= 2^s."""
    k = 0
    while 3**k < 2**s:
        k += 1
    return k


def odd(n):
    n = abs(n)
    return n >> v2(n) if n else 0


class Orb:
    def __init__(self, x0):
        self.x0 = x0
        self.xs = orbit(x0)
        self.z = [x + 1 for x in self.xs]
        self.z0 = self.z[0]
        self.O, self.E = prefix(self.xs)
        self.ell = levels(self.O, self.E)
        self.k = [o - l for o, l in zip(self.O, self.ell)]
        self.pd = pd_times(self.xs)
        self.n = len(self.xs) - 7

    def col(self, t, h):
        a = self.ell[t] - h
        if a < 0 or a > self.O[t]:
            return None
        u, r = divmod(self.z[t], 3**a)
        A = 3 ** (self.O[t] - a)
        B, rem = divmod(self.E[t] - 2**t * r, 3**a)
        need(rem == 0, 'full constant division')
        need(A * self.z0 + B == 2**t * u, 'column pair evaluates to 2^t u_t')
        return dict(a=a, u=u, r=r, A=A, B=B)

    def window(self, t, h, M):
        if t + M > self.n:
            return None
        W = []
        for s in range(M + 1):
            c = self.col(t + s, h)
            if c is None:
                return None
            e = Kc(s) - (self.k[t + s] - self.k[t])
            need(e >= 0, 'common clock dominates')
            W.append(3**e * c['u'])
        return W


def innovation_rows(Ws, m):
    rows = []
    for s in range(m):
        f = 3 ** (Kc(s + 1) - Kc(s))
        rows.append([2 * W[s + 1] - f * W[s] for W in Ws])
    return rows


def kernel_lll(rows, n):
    if not rows:
        return [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    M = fmpz_mat([[rows[s][j] for s in range(len(rows))] for j in range(n)])
    H, U = M.hnf(transform=True)
    rk = M.rank()
    basis = [[int(U[i, j]) for j in range(n)] for i in range(rk, n)]
    if not basis:
        return []
    L = fmpz_mat(basis).lll()
    out = [[int(L[i, j]) for j in range(n)] for i in range(L.nrows())]
    for b in out:
        for r in rows:
            need(sum(x * y for x, y in zip(r, b)) == 0, 'kernel vector')
    return out


def pair(ob, starts, h, gamma, T=None):
    sup = [t for t, g in zip(starts, gamma) if g]
    if T is None:
        T = max(sup)
    A = B = N0 = 0
    for t, g in zip(starts, gamma):
        if not g:
            continue
        c = ob.col(t, h)
        A += g * c['A'] * 2 ** (T - t)
        B += g * c['B'] * 2 ** (T - t)
        N0 += g * c['u']
    need(A * ob.z0 + B == 2**T * N0, 'complete pair evaluation 2^T N_0')
    return A, B, N0, T


def report(ob, A, B):
    z0 = ob.z0
    g = math.gcd(A, B)
    if g == 0:
        return dict(zero=True)
    a, b = A // g, B // g
    ev = a * z0 + b
    out = dict(content=str(g), content_v2=v2(g), odd_content=str(odd(g)))
    if ev == 0:
        need((a, b) in ((1, -z0), (-1, z0)), 'zero evaluation is the primitive zero line')
        out.update(zero_line=True, primitive=[a, b])
        return out
    prec = v2(ev)
    H = max(abs(a), abs(b))
    sur = prec - math.log2(H)
    # plane-collapse ceiling: |ev| <= (z0+1)H, so sur <= log2(z0+1)-log2 odd(ev)
    need(abs(ev) <= (z0 + 1) * H, 'trivial consumer')
    need(sur <= math.log2(z0 + 1) - math.log2(odd(ev)) + 1e-9, 'odd-part ceiling')
    out.update(
        zero_line=False,
        precision=prec,
        log2_height=math.log2(H),
        surplus=sur,
        ceiling=math.log2(z0 + 1),
        deficit=math.log2(z0 + 1) - sur,
        odd_eval_log2=math.log2(odd(ev)),
    )
    return out
