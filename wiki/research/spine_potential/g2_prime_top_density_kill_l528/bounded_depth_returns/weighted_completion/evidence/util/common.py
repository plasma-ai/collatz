"""Exact integer kernel, modular rank and affine-prefix helpers."""

P, Q, R = (243, 128, 115)


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def valuation(value):
    need(value != 0, "valuation needs a nonzero integer")
    return (abs(value) & -abs(value)).bit_length() - 1


"Realized-value trichotomy for equal-profile macro windows (exact).\n\nMacro recurrence  Q z_{i+1} = P z_i + e_i,  e_i = e0 + delta*eps_i.\nWindow relation at level m, support [0,n]:  sum_i g_i eps_{i+r} = t  (r<m).\nRealized value  N = (P-Q) sum g_i z_i + (e0*S + delta*t),  S=sum g_i,  Q^m | N.\nPulled back:    Q^n N = A z_0 + B.\n"
from math import gcd, log2
from flint import fmpz_mat


def seed_mod(e, P, Q, L):
    """least nonnegative z0 mod Q^L with Q z' = P z + e_i integral for L steps."""
    mod = Q**L
    inv = pow(P, -1, mod)
    z = 0
    for i in reversed(range(L)):
        z = (Q * z - e[i]) * inv % mod
    x = z
    for i in range(L):
        num = P * x + e[i]
        if not num % Q == 0:
            raise RuntimeError("exact arithmetic obligation failed")
        x = num // Q
    return z


def orbit(z0, e, P, Q, L):
    zs = [z0]
    for i in range(L):
        num = P * zs[-1] + e[i]
        if not num % Q == 0:
            raise RuntimeError((i, zs[-1]))
        zs.append(num // Q)
    return zs


def kernel(eps, m, n):
    """saturated integer basis of {(g_0..g_n,t): sum g_i eps_{i+r} - t = 0, r<m}."""
    rows = [[eps[i + r] for r in range(m)] for i in range(n + 1)] + [[-1] * m]
    A = fmpz_mat(rows)
    H, U = A.hnf(transform=True)
    rk = A.rank()
    K = [[int(U[i, j]) for j in range(n + 2)] for i in range(rk, n + 2)]
    return (K, rk)


def weighted_lll(K, w):
    if not K:
        return []
    M = fmpz_mat([[K[i][j] * w[j] for j in range(len(w))] for i in range(len(K))])
    R = M.lll()
    out = []
    for i in range(R.nrows()):
        v = [int(R[i, j]) for j in range(len(w))]
        if not all((v[j] % w[j] == 0 for j in range(len(w)))):
            raise RuntimeError("exact arithmetic obligation failed")
        out.append([v[j] // w[j] for j in range(len(w))])
    return out


def deposits(e, P, Q, n):
    D = [0]
    for i in range(n):
        D.append(P * D[-1] + Q**i * e[i])
    return D


class Tape:
    def __init__(self, eps, P=243, Q=128, e0=136, delta=36, name=""):
        self.eps, self.P, self.Q, self.e0, self.delta, self.name = (
            eps,
            P,
            Q,
            e0,
            delta,
            name,
        )
        self.e = [e0 + delta * x for x in eps]
        self.r = P / Q
        self.emax = max(self.e) if self.e else 0
        self.c = self.emax / (P - Q)

    def analyze(self, m, n, seed=None, lll=True):
        P, Q, e0, de = (self.P, self.Q, self.e0, self.delta)
        eps = self.eps
        L = n + m
        if not len(eps) >= L:
            raise RuntimeError("exact arithmetic obligation failed")
        K, rk = kernel(eps, m, n)
        w = [max(1, round((P - Q) * self.r**i)) for i in range(n + 1)] + [de]
        B = weighted_lll(K, w) if lll else K
        D = deposits(self.e, P, Q, n)
        smin = seed_mod(self.e, P, Q, L)
        z0 = smin if seed is None else seed
        recs = []
        for g in B:
            gam, t = (g[:-1], g[-1])
            S = sum(gam)
            const = e0 * S + de * t
            W = (P - Q) * sum((abs(x) * self.r**i for i, x in enumerate(gam))) + abs(
                const
            )
            A = (P - Q) * sum((x * P**i * Q ** (n - i) for i, x in enumerate(gam)))
            Bc = (P - Q) * sum(
                (x * D[i] * Q ** (n - i) for i, x in enumerate(gam))
            ) + const * Q**n
            val = A * z0 + Bc
            if not val % Q ** (n + m) == 0:
                raise RuntimeError("exact arithmetic obligation failed")
            recs.append(
                dict(
                    g=g,
                    W=W,
                    A=A,
                    B=Bc,
                    l1=sum((abs(x) for x in gam)),
                    sup=max((abs(x) for x in g)),
                    imax=max([i for i, x in enumerate(gam) if x] or [0]),
                )
            )
        recs.sort(key=lambda d: d["W"])
        d1 = None
        W2 = None
        for d in recs:
            if d["A"] == 0 and d["B"] == 0:
                continue
            if d1 is None:
                d1 = d
                continue
            if d1["A"] * d["B"] - d1["B"] * d["A"] != 0:
                W2 = max(d1["W"], d["W"])
                break
        triv = sum((1 for d in recs if d["A"] == 0 and d["B"] == 0))
        nontriv_noA = sum((1 for d in recs if d["A"] == 0 and d["B"] != 0))
        out = dict(
            name=self.name,
            m=m,
            n=n,
            alpha=n / m,
            rank_E=rk,
            k=len(K),
            trivial_in_basis=triv,
            A0B_nonzero=nontriv_noA,
            seed_min_bits=smin.bit_length(),
            W_first=log2(recs[0]["W"]) if recs else None,
            W_last=log2(recs[-1]["W"]) if recs else None,
            floor_bits=7 * m * (Q.bit_length() - 1) / 7 - log2(W2) if W2 else None,
            max_rate=(Q.bit_length() - 1) * m - n * log2(self.r),
        )
        if d1 is not None:
            a, b = (d1["A"], d1["B"])
            g_ = gcd(a, b)
            out["first_image_primitive"] = (
                (a // g_, b // g_)
                if abs(a // g_) < 10**6
                else ("big", (a // g_).bit_length())
            )
        out["low_weight"] = min((d["l1"] for d in recs if d["l1"] > 0), default=None)
        out["_recs"] = recs
        return out


def divide_source(g, P=243, Q=128):
    """divide polynomial g(X)=sum g_i X^i by (Q X - P) if exact; return quotient or None."""
    b = []
    prev = 0
    for j in range(len(g) - 1):
        num = Q * prev - g[j]
        if num % P:
            return None
        bj = num // P
        b.append(bj)
        prev = bj
    if Q * prev != g[-1]:
        return None
    return b


def rank_mod(rows, prime):
    a = [[x % prime for x in row] for row in rows]
    r = 0
    for c in range(len(a[0])):
        j = next((j for j in range(r, len(a)) if a[j][c]), None)
        if j is None:
            continue
        a[j], a[r] = (a[r], a[j])
        inv = pow(a[r][c], -1, prime)
        a[r] = [x * inv % prime for x in a[r]]
        for j in range(r + 1, len(a)):
            factor = a[j][c]
            a[j] = [(x - factor * y) % prime for x, y in zip(a[j], a[r])]
        r += 1
        if r == len(a):
            break
    return r
