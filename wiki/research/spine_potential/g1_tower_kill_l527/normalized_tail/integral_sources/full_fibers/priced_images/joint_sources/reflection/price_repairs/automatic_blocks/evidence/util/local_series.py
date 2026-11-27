"""Multiplicity of the cyclotomic factor Phi_m in Z_{n,h}(Q,X)=det(w_{a+h b}(Q,X)),
w_{j+1}=Q^{d_j} w_j - 2^{j+1}, w_0=X-1, measured modulo a prime p = 1 mod m as
ord_{eps} det at Q=zeta_m+eps for random X (an upper bound for the content
multiplicity; equal to it for generic X and p).  Valuation pivoting over
F_p[eps]/eps^K with a conservative precision counter."""

from .checks import require
import sys, json, random
from flint import nmod_poly

P = 720720 * 93 + 1


def isprime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = (n - 1, 0)
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


k = 1
while not isprime(720720 * k + 1):
    k += 1
P = 720720 * k + 1


def tau(i):
    return bin(i).count('1') & 1


def depth(kind, d0, i):
    if kind == 'thue':
        return d0 + i + tau(i)
    if kind == 'plain':
        return d0 + i
    if kind.startswith('per'):
        return d0 + i + tau(i % int(kind[3:]))
    if kind.startswith('rand'):
        return d0 + i + (1103515245 * (i + int(kind[4:]) * 7919) + 12345 >> 16 & 1)
    raise ValueError(kind)


def zeta(m):
    g = 2
    while True:
        z = pow(g, (P - 1) // m, P)
        if all(
            (
                pow(z, m // q, P) != 1
                for q in range(2, m + 1)
                if m % q == 0 and isprime(q)
            )
        ):
            return z
        g += 1


def trunc(f, K):
    c = f.coeffs()[:K]
    return nmod_poly(c, P)


def val(f):
    c = f.coeffs()
    for i, x in enumerate(c):
        if int(x) != 0:
            return i
    return None


def series_pow(z, e, K):
    c = []
    b = 1
    for kk in range(min(K, e + 1)):
        c.append(b * pow(z, e - kk, P) % P)
        b = b * (e - kk) * pow(kk + 1, P - 2, P) % P
    return nmod_poly(c, P)


def inv_unit(u, K):
    c0 = int(u.coeffs()[0])
    g = nmod_poly([pow(c0, P - 2, P)], P)
    prec = 1
    while prec < K:
        prec = min(2 * prec, K)
        g = trunc(g * (2 - trunc(u * g, prec)), prec)
    return g


def det_val(M, K):
    n = len(M)
    M = [row[:] for row in M]
    tot = 0
    prec = K
    rows = list(range(n))
    cols = list(range(n))
    for step in range(n):
        best = None
        for i in rows:
            for j in cols:
                v = val(M[i][j])
                if v is not None and v < prec and (best is None or v < best[0]):
                    best = (v, i, j)
                    if v == 0:
                        break
            if best and best[0] == 0:
                break
        if best is None:
            return (tot + prec, True)
        v, i0, j0 = best
        tot += v
        piv = nmod_poly(M[i0][j0].coeffs()[v:], P)
        pinv = inv_unit(piv, prec)
        rows.remove(i0)
        cols.remove(j0)
        for i in rows:
            a = M[i][j0]
            if val(a) is None:
                continue
            f = trunc(nmod_poly(a.coeffs()[v:], P) * pinv, prec)
            for j in cols:
                M[i][j] = trunc(M[i][j] - f * M[i0][j], prec)
        prec -= v
        if prec <= 0:
            return (tot, True)
    return (tot, False)


def run(kind, d0, n, h, m, K, a=0, seed=1):
    z = zeta(m)
    rng = random.Random(seed * 1000 + m)
    X = rng.randrange(1, P)
    J = a + (h + 1) * (n - 1) + 1
    w = [nmod_poly([(X - 1) % P], P)]
    for j in range(J):
        w.append(
            trunc(series_pow(z, depth(kind, d0, j), K) * w[-1], K) - pow(2, j + 1, P)
        )
    M = [[w[a + i + h * b] for b in range(n)] for i in range(n)]
    t, cap = det_val(M, K)
    return dict(kind=kind, d0=d0, n=n, h=h, m=m, a=a, mult=t, capped=cap, K=K, p=P)
