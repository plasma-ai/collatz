"""Original-coordinate norm from the complete carry module."""
from math import gcd, lcm
import selector_test as Q
from types import SimpleNamespace
S = SimpleNamespace(cs=Q.cs, integral=Q.J.integral, vf=Q.cs.verify_forms)
cs, integral, vf = S.cs, S.integral, S.vf

def norm_data(d, N):
    f = cs.coefficients(d, N + 1)
    basis = cs.module(f, N)
    n = max(cs.degree(r) for r in basis)
    if not all(cs.degree(r) == n for r in basis): return None
    ep = 1 + sum(c for j, c in f.items() if j <= N)
    H = N + (ep.bit_length() - 1) + 1
    w = [2**i * 3**(n - i) for i in range(n + 1)]
    rows = []
    for P, B in basis:
        pp = [int(P[i]) for i in range(n + 1)]; bb = [int(B[i]) for i in range(n + 1)]
        a = cs.dot(pp, w); b = cs.dot(bb, w) + a; c = gcd(a, b)
        rows.append((pp, (a // c, b // c), c))
    u1, u2 = rows[0][1], rows[1][1]
    D = cs.combine.det(u1, u2); kappa = lcm(rows[0][2], rows[1][2])
    Q = [cs.scale(r[0], kappa // r[2]) for r in rows]
    T = [(wi * (Q[0][i] * u2[1] - Q[1][i] * u1[1]), wi * (-Q[0][i] * u2[0] + Q[1][i] * u1[0])) for i, wi in enumerate(w)]
    return dict(T=T, H=H, scale=kappa * abs(D), n=n)
