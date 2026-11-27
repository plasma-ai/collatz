"""Literal residue columns and full fixed-seed pairs; finite local tails only.

Finite checks do not assert an infinite integer realization or an H2 supplier.
"""

from __future__ import annotations

import math
from fractions import Fraction as Q

from flint import fmpz_mat
from util.literal_orbits import levels, need, orbit, pd_times, prefix, v2


def v3(n):
    n = abs(n)
    k = 0
    while n and n % 3 == 0:
        n //= 3
        k += 1
    return k


def int_kernel(rows, ncols):
    M = fmpz_mat([[rows[s][j] for s in range(len(rows))] for j in range(ncols)])
    H, U = M.hnf(transform=True)
    rk = M.rank()
    basis = [[int(U[i, j]) for j in range(ncols)] for i in range(rk, ncols)]
    for b in basis:
        for r in rows:
            need(sum(x * y for x, y in zip(r, b)) == 0, 'kernel vector')
    return basis


class Orbit:
    def __init__(self, x0):
        self.xs = orbit(x0)
        self.z = [x + 1 for x in self.xs]
        self.z0 = self.z[0]
        self.O, self.E = prefix(self.xs)
        self.ell = levels(self.O, self.E)
        self.pd = pd_times(self.xs)

    def tail(self, t, n):
        cn = Q(self.E[n], 3 ** self.O[n])
        ct = Q(self.E[t], 3 ** self.O[t])
        return Q(3 ** self.O[t], 2**t) * (cn - ct)

    def clean_residual(self, t, n):
        f = self.tail(t, n)
        for a in range(1, self.ell[t] + 1):
            if (self.z[t] % 3**a) + f < 3**a:
                return a
        return None

    def column(self, t, h, s):
        j = t + s
        a = self.ell[j] - h
        need(0 <= a <= self.O[j], 'available residual level')
        r = self.z[j] % 3**a
        u = self.z[j] // 3**a
        need((self.E[j] - 2**j * r) % 3**a == 0, 'full constant division')
        return a, r, u

    def pair(self, starts, hh, gamma, m, T):
        A = B = N = 0
        for t, h, g in zip(starts, hh, gamma):
            j = t + m
            a, r, u = self.column(t, h, m)
            A += g * (3 ** self.O[j] // 3**a) * 2 ** (T - j)
            B += g * ((self.E[j] - 2**j * r) // 3**a) * 2 ** (T - j)
            N += g * u
        need(A * self.z0 + B == 2**T * N, 'one fixed-seed complete pair')
        return A, B, N


def primitive_report(A, B, N, z0, T):
    g = math.gcd(A, B)
    a, b = A // g, B // g
    ev = a * z0 + b
    prec = v2(ev)
    h = abs(a) + abs(b)
    need(2**prec <= z0 * h, 'same-index primitive consumer (ceiling)')
    surplus = prec - math.log2(h)
    return dict(
        primitive=[str(a), str(b)],
        log2_abs_primitive=[
            math.log2(abs(a)) if a else None,
            math.log2(abs(b)) if b else None,
        ],
        odd_content=str(g >> v2(g)),
        precision=prec,
        log2_height=math.log2(h),
        surplus=surplus,
        deficit_to_log2_z0=math.log2(z0) - surplus,
        primitive_odd_value=str(abs(ev) >> prec),
    )


def bank(Ob, m, kappa, start_index, V=2, ncols_max=24):
    pd = [t for t in Ob.pd if v2(Ob.z[t]) <= V]
    b = pd[start_index]
    a_b = Ob.clean_residual(b, min(len(Ob.xs) - 7, b + m + 1))
    if a_b is None:
        return None
    u_b = Ob.z[b] // 3**a_b
    span = max(1, math.ceil(kappa * math.log2(u_b)))
    last = b + span
    if last + m >= len(Ob.xs) - 7:
        return dict(
            first_start=b, kappa=kappa, span=span, m=m, failure='orbit ends before span'
        )
    cand = {}
    for t in pd:
        if t < b or t > last:
            continue
        a = Ob.clean_residual(t, t + m)
        if a is None:
            continue
        h = Ob.ell[t] - a
        if h < 0 or any(
            Ob.ell[t + s] - h < 0 or Ob.ell[t + s] - h > Ob.O[t + s]
            for s in range(m + 1)
        ):
            continue
        prof = tuple(Ob.O[t + s] - Ob.O[t] for s in range(m + 1))
        cand.setdefault(prof, []).append((t, h, a))
    if not cand:
        return dict(
            first_start=b, kappa=kappa, span=span, m=m, failure='no clean columns'
        )
    prof0, cols = max(cand.items(), key=lambda kv: len(kv[1]))
    if len(cols) > ncols_max:
        step = len(cols) / ncols_max
        cols = [cols[int(i * step)] for i in range(ncols_max)]
    starts = [c[0] for c in cols]
    hh = [c[1] for c in cols]
    aa = [c[2] for c in cols]
    rec = dict(
        first_start=b,
        log2_u_first=math.log2(u_b),
        kappa=kappa,
        span=span,
        m=m,
        profile=list(prof0),
        ncols=len(starts),
        residuals=aa,
        refinements=hh,
        starts=starts,
    )
    if len(starts) < m + 3:
        rec['failure'] = 'insufficient same-profile clean columns'
        return rec
    return rec
