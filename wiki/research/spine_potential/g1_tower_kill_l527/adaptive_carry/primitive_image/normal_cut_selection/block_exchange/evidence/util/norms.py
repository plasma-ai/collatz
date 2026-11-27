"""Complete coefficient norms from the retained rational module basis."""

from fractions import Fraction as F
from math import gcd, lcm
from integral import cs

combine, forms, verify_forms = (cs.combine, cs.forms, cs.verify_forms)


def setup(kind, N):
    controls = {"seed7": (7, 3, 1), "seed63728127": (63728127, 3, 1)}
    if kind in controls:
        M, _, _ = controls[kind]
        f = cs.orbit_coefficients(M, N + 1)
    elif kind == "burst":
        letters = cs.burst_word(300)
        f = cs.word_coefficients(letters, N + 1)
        M = None
    else:
        d = (
            forms.depths("tm", 2000)
            if kind == "tm"
            else [4 + i * i for i in range(1000)]
        )
        f = cs.coefficients(d, N + 1)
        M = None
    basis = cs.module(f, N)
    n = max((cs.degree(r) for r in basis))
    normal = all((cs.degree(r) == n for r in basis))
    ep = 1 + sum((c for j, c in f.items() if j <= N))
    E = ep.bit_length() - 1
    H = N + E + 1
    w = [2**i * 3 ** (n - i) for i in range(n + 1)]
    prec = max(3 * N + 256, H + 128)
    if M is None:
        src = (
            cs.word_source(letters, prec)
            if kind == "burst"
            else verify_forms.original_seed(d, prec)
        )
    else:
        src = M
    rows = []
    for P, B in basis:
        pp = [int(P[i]) for i in range(n + 1)]
        bb = [int(B[i]) for i in range(n + 1)]
        aa = cs.dot(pp, w)
        a = aa
        b = cs.dot(bb, w) + aa
        c = gcd(a, b)
        rows.append((pp, (a // c, b // c), c))
    u1, u2 = (rows[0][1], rows[1][1])
    D = combine.det(u1, u2)
    kappa = lcm(rows[0][2], rows[1][2])
    Q = [cs.scale(r[0], kappa // r[2]) for r in rows]
    T = [
        (
            wi * (Q[0][i] * u2[1] - Q[1][i] * u1[1]),
            wi * (-Q[0][i] * u2[0] + Q[1][i] * u1[0]),
        )
        for i, wi in enumerate(w)
    ]
    scale_ = kappa * abs(D)
    width = (
        max(
            (
                abs(
                    F(M if M is not None else 0)
                    + 1
                    + sum((F(c * 2**j, 3**j) for j, c in f.items() if j <= k), F(0))
                )
                for k in range(n + 1)
            )
        )
        if M is not None
        else None
    )
    return dict(
        f=f,
        n=n,
        N=N,
        H=H,
        normal=normal,
        T=T,
        scale=scale_,
        src=src,
        M=M,
        width=width,
        prec=prec,
    )


def cost(S, z):
    return F(cs.l1(cs.apply(S["T"], z)), S["scale"])


def gamma(S, M):
    best = F(0)
    arg = None
    for t0, t1 in S["T"]:
        v = (t1, -t0)
        if v == (0, 0):
            continue
        r = F(abs(v[0] * M + v[1])) / cost(S, v)
        if r > best:
            best, arg = (r, v)
    return (best, arg)
