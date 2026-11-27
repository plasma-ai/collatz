"""Exact endpoint-mass first test and bounded-window inflation controls."""

from fractions import Fraction as F
import sys

sys.set_int_max_str_digits(0)
from source_ledger import child


def need(v, s):
    if not v:
        raise RuntimeError(s)


def run(m, N, B, live_only=False):
    x, p, c = m, 1, 0
    L, U = F(0), B
    best = F(0)
    bestn = 0
    coins = 0
    rows = []
    live = True
    for n in range(N + 1):
        lam = F(p, 1 << n)
        beta = lam * (U - L)
        need(p * (m + 1) + c == (1 << n) * (x + 1), 'full original')
        H = 1 / (m + 1 + L) - 1 / (m + 1 + U)
        Z = (1 << n) * H
        need(Z == p * beta / ((x + 1) * (x + 1 + beta)), 'full two-endpoint identity')
        if lam < 1:
            live = False
        if live_only and not live:
            break
        if Z > best:
            best, bestn = Z, n
        rows.append(
            dict(
                n=n,
                x=str(x),
                p=str(p),
                c=str(c),
                L=str(L),
                U=str(U),
                beta=str(beta),
                mass=str(Z),
                live=live,
            )
        )
        if n == N:
            break
        e = x % 2
        nxt = child(x, p, c, n, L, U, e, B)
        if nxt is None:
            break
        if child(x, p, c, n, L, U, 1 - e, B) is None:
            coins += 1
        x, p, c, L, U = nxt
    out = dict(
        m=str(m),
        B=str(B),
        limit=N,
        live_only=live_only,
        admitted=rows[-1]['n'],
        best=str(best),
        best_float=float(best),
        bestn=bestn,
        coin_count=coins,
        records=rows,
    )
    return out


def small_exhaustion(depth):
    # At each surviving prefix <=depth, only the least positive residue can
    # maximize H. At exhaustion inspect its whole forced continuation.
    B = F(3, 2)
    stack = [(0, 0, 0, 1, 0, F(0), B)]
    best = F(0)
    arg = None
    count = 0
    while stack:
        n, r, x, p, c, L, U = stack.pop()
        count += 1
        if n and r.bit_length() == n:
            m = r
            xx, pp, cc, LL, UU, k = x, p, c, L, U, n
            while k < 1000:
                H = 1 / (m + 1 + LL) - 1 / (m + 1 + UU)
                Z = (1 << k) * H
                if Z > best:
                    best, arg = Z, (m, k, str(LL), str(UU))
                z = child(xx, pp, cc, k, LL, UU, xx % 2, B)
                if z is None:
                    break
                xx, pp, cc, LL, UU = z
                k += 1
            need(k < 1000, 'no continuation cap')
        if n == depth:
            continue
        for e in (0, 1):
            bit = (e - x) % 2
            rr = r + (bit << n)
            z = x + bit * p
            nxt = child(z, p, c, n, L, U, e, B)
            if nxt is not None:
                xx, pp, cc, LL, UU = nxt
                stack.append((n + 1, rr, xx, pp, cc, LL, UU))
    return dict(bits=depth, nodes=count, best=str(best), arg=arg)
