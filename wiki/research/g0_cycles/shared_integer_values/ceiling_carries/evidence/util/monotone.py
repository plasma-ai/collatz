"""Stabilization-orbit monotonicity (SOM) test.

Source: a y_i + c = 2^e_i y_(i+1), word e primitive, D = 2^E - a^K > 0.
Normalize at a minimum of K S_i - E i; f = 2^s, forcing F = c f,
balanced eps, M z = (2^eps_i z_(i+1) - a z_i). h_0 = sigma(F),
h_(j+1) = sigma(2 h_j), z_j = M^-1 h_j.  Integer branch => z_0 <= z_1 <= ...
eventually constant.  J = least j with z_(j+1) not >= z_j (inf if never).
"""
import itertools, json, sys
from math import gcd


def balanced(K, E):
    T = [-(-E*i//K) for i in range(K+1)]
    return [T[i+1]-T[i] for i in range(K)], T[:K]


def normalize(e, K, E):
    S = [0]
    for v in e[:-1]:
        S.append(S[-1]+v)
    m = min(range(K), key=lambda i: K*S[i]-E*i)
    e = e[m:]+e[:m]
    S = [0]
    for v in e[:-1]:
        S.append(S[-1]+v)
    eps, T = balanced(K, E)
    s = [S[i]-T[i] for i in range(K)]
    assert min(s) == 0 and s[0] == 0
    return e, eps, T, s


def odometer(c, eps, a):
    """Least u>=0 with c - M u < 2^eps: u_(i+1)=floor((c_i+a u_i)/2^eps_i)."""
    K = len(c)
    def psi(t):
        u = t
        for i in range(K):
            u = max(0, (c[i]+a*u) >> eps[i])
        return u
    lo = 0
    while True:
        nxt = psi(lo)
        if nxt <= lo:
            break
        lo = nxt
    u = [0]*K
    u[0] = lo
    for i in range(K-1):
        u[i+1] = max(0, (c[i]+a*u[i]) >> eps[i])
    assert max(0, (c[K-1]+a*u[K-1]) >> eps[K-1]) == u[0]
    h = [c[i]-(2**eps[i])*u[(i+1) % K]+a*u[i] for i in range(K)]
    assert all(0 <= h[i] < 2**eps[i] for i in range(K)), 'legal stable'
    return h, u


def numerators(d, eps, T, a, D):
    """n_i = D * (M^-1 d)_i, exact integers."""
    K = len(d)
    n0 = sum(a**(K-1-i)*2**T[i]*d[i] for i in range(K))
    n = [n0]
    for i in range(K-1):
        v = a*n[-1]+D*d[i]
        assert v % 2**eps[i] == 0
        n.append(v >> eps[i])
    return n


def orbit_J(F, eps, T, a, D, jmax=60):
    h, u = odometer(F, eps, a)
    hs, us = [h], [u]
    seen = {tuple(h): 0}
    for j in range(jmax):
        h2, u2 = odometer([2*v for v in h], eps, a)
        dn = numerators([p-q for p, q in zip(h2, h)], eps, T, a, D)
        if min(dn) < 0:
            return j, hs + [h2], us + [u2], dn
        if tuple(h2) == tuple(h):
            return None, hs, us, dn   # fixed: integer-branch signature
        h = h2
        hs.append(h); us.append(u2)
        if tuple(h) in seen:
            return 'cycle', hs, us, dn
        seen[tuple(h)] = len(hs)-1
    return 'jmax', hs, us, None


def run_word(e, a=3, c=1):
    K, E = len(e), sum(e)
    D = 2**E-a**K
    e2, eps, T, s = normalize(list(e), K, E)
    f = [2**v for v in s]
    F = [c*v for v in f]
    N0 = sum(a**(K-1-i)*2**sum(e2[:i]) for i in range(K))*c
    integral = N0 % D == 0
    J, hs, us, dn = orbit_J(F, eps, T, a, D)
    return dict(e=e2, K=K, E=E, D=D, g=gcd(D, N0), integral=integral,
                stable=all(F[i] < 2**eps[i] for i in range(K)), J=J,
                steps=len(hs)-1)


def primitive_words(K, E, lo=1):
    for comp in itertools.product(range(lo, E-K+2), repeat=K):
        if sum(comp) != E:
            continue
        rots = [comp[i:]+comp[:i] for i in range(K)]
        if comp != min(rots) or len(set(rots)) < K:
            continue
        yield list(comp)
