"""Exact odd-step source construction and finite congruence kernels."""

import random
from flint import fmpz_mat


def v2(z):
    return None if z == 0 else (abs(z) & -abs(z)).bit_length() - 1


def series_from_word(word, a, c, N):
    """phi'_n for n=1..N from a parity word (1 = odd step); returns (phi, last index)."""
    phi = [0] * (N + 1)
    G = 0
    n = -1
    j = 0
    Gprev = 0
    for b in word:
        if b == 1:
            if n >= 0:
                if n + 1 > N:
                    break
                phi[n + 1] = c * 2 ** (Gprev + 1) * (2**j - 1)
            n += 1
            Gprev = G
            j = 0
        else:
            j += 1
            G += 1
    return (phi, n)


def orbit_word(x0, a, c, steps):
    w = []
    x = x0
    xs = []
    for _ in range(steps):
        xs.append(x)
        if x % 2:
            w.append(1)
            x = (a * x + c) // 2
        else:
            w.append(0)
            x //= 2
    return (w, xs)


def y_from_orbit(x0, a, c, word, N):
    ys = []
    G = 0
    x = x0
    for b in word:
        if b == 1:
            ys.append(2**G * ((a - 2) * x + c))
            if len(ys) > N:
                break
            x = (a * x + c) // 2
        else:
            G += 1
            x //= 2
    return ys


def build_lattice(phi, D, mods, a):
    """basis of {Q in Z^{D+1}: r_n(Q)=0 mod 2^{mods[n]}}; weighted LLL."""
    w = [2**k * a ** (D - k) for k in range(D + 1)]
    basis = [[1 if i == k else 0 for k in range(D + 1)] for i in range(D + 1)]
    rows = sorted(mods)
    cnt = 0

    def lll(bs):
        M = fmpz_mat([[b[k] * w[k] for k in range(D + 1)] for b in bs]).lll()
        out = []
        for i in range(D + 1):
            out.append([int(M[i, k]) // w[k] for k in range(D + 1)])
        return out

    for n in rows:
        m = mods[n]
        if m <= 0:
            continue
        mod = 1 << m
        vals = [
            sum((b[k] * phi[n - k] for k in range(D + 1) if 0 < n - k < len(phi))) % mod
            for b in basis
        ]
        best = None
        for i, v in enumerate(vals):
            if v:
                vv = v2(v)
                if best is None or vv < best[1]:
                    best = (i, vv)
        if best is None:
            continue
        i, mu = best
        u = vals[i] >> mu
        mm = 1 << m - mu
        uinv = pow(u, -1, mm)
        bi = basis[i]
        for jj in range(D + 1):
            if jj != i and vals[jj]:
                t = (vals[jj] >> mu) * uinv % mm
                if t > mm // 2:
                    t -= mm
                basis[jj] = [basis[jj][k] - t * bi[k] for k in range(D + 1)]
        basis[i] = [mm * x for x in bi]
        cnt += 1
        if cnt % 6 == 0:
            basis = lll(basis)
    return lll(basis)


def evaluate(Q, phi, D, a, Nmax):
    P = [
        sum((Q[k] * phi[j - k] for k in range(j + 1) if 0 < j - k))
        for j in range(D + 1)
    ]
    A = sum((P[j] * 2**j * a ** (D - j) for j in range(D + 1)))
    B = sum((Q[j] * 2**j * a ** (D - j) for j in range(D + 1)))
    e = Nmax + 1
    for n in range(D + 1, Nmax + 1):
        r = sum((Q[k] * phi[n - k] for k in range(D + 1) if 0 < n - k))
        if r:
            e = min(e, n + v2(r))
            if n >= e:
                break
    return (A, B, e)


def random_word(seed, length, deep0=4):
    rnd = random.Random(seed)
    w = []
    i = 0
    while len(w) < length:
        d = deep0 + i // 2
        w += [1] * d + [0] * rnd.choice([1, 1, 2, 3])
        for _ in range(rnd.randint(d // 3, d)):
            w += [1] * rnd.choice([1, 1, 2]) + [0] * rnd.choice([1, 1, 2, 2, 3])
        i += 1
    return w[:length]
