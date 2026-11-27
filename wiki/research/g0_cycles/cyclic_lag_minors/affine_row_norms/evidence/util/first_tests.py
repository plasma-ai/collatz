"""Exact first tests of the corrected cofactor and shifted full-norm route.

Finite exact experiment. No finite outcome is a uniform supplier.
Run under the memory wrapper; all deciding comparisons are rational/integer.
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json

import sympy as sp

X = sp.Symbol("X")


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def frac(q):
    return F(int(sp.numer(q)), int(sp.denom(q)))


def source(w, mu=3, c=1):
    K, A, B = len(w), sum(w), [0]
    for a in w[:-1]:
        B.append(B[-1] + a)
    D = 2**A - mu**K
    S = c * sum(mu ** (K - 1 - j) * 2**b for j, b in enumerate(B))
    xs = [F(S, D)]
    for a in w[:-1]:
        xs.append((mu * xs[-1] + c) / 2**a)
    need((mu * xs[-1] + c) / 2**w[-1] == xs[0], "closing seam")
    t = [2**b * x for b, x in zip(B, xs)]
    T = sum(sp.Rational(v.numerator, v.denominator) * X ** (K - 1 - j)
            for j, v in enumerate(t))
    SX = c * sum(2**b * X ** (K - 1 - j) for j, b in enumerate(B))
    f = X**K - 2**A
    need(sp.expand((X - mu) * T - SX - sp.Rational(xs[0]) * f) == 0,
         "cofactor polynomial")
    if mu % 2:
        need(all(v.denominator == 1 for v in t) ==
             all(v.denominator == 1 for v in xs), "ordinary equivalence")
    return K, A, B, D, xs, t, T, SX, f


def valuation(q, p):
    q = F(q)
    need(q != 0, "valuation of zero")
    n, d, v = abs(q.numerator), q.denominator, 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def native(q, mu):
    if not q:
        return F(0)
    return abs(q) / (F(2) ** valuation(q, 2) * F(mu) ** valuation(q, mu))


def root_bounds(K, A):
    lo, hi = F(1), F(2 ** ((A + K - 1) // K))
    for _ in range(100):
        mid = (lo + hi) / 2
        if mid**K <= 2**A:
            lo = mid
        else:
            hi = mid
    need(lo**K <= 2**A <= hi**K, "root bounds")
    return lo, hi


def square_bounds(lo, hi):
    return (F(0) if lo <= 0 <= hi else min(lo*lo, hi*hi),
            max(lo*lo, hi*hi))


def shifted_tests(name, w, mu, c):
    K, A, B, D, xs, t, T, SX, f = source(w, mu, c)
    ordinary = all(x.denominator == 1 for x in xs)
    q = lcm(*(x.denominator for x in xs))
    lo, hi = root_bounds(K, A)
    y = [tuple(sorted((v / lo**j, v / hi**j))) for j, v in enumerate(t)]
    llo, lhi = sum(v[0] for v in y), sum(v[1] for v in y)
    near = (llo + F(1, 2)).numerator // (llo + F(1, 2)).denominator
    need(near == (lhi + F(1, 2)).numerator // (lhi + F(1, 2)).denominator,
         "certified nearest Fourier sum")
    shifts = sorted({0, near, round(xs[0])})
    records = []
    for n in shifts:
        U = T - n * X**(K-1)
        N = frac(sp.resultant(f, U, X))
        Nc = frac(sp.resultant(f, q*U, X))
        need(Nc == q**K * N, "degree-K clearing")
        need(not Nc or native(Nc, mu) >= 1, "cleared ordinary norm floor")
        if ordinary:
            need(N.denominator == 1, "ordinary algebra norm integral")
            need(not N or native(N, mu) >= 1, "ordinary norm floor")
        rec = dict(n=n, norm=str(N), native=str(native(N, mu)),
                   cleared_native=str(native(Nc, mu)), nonzero=bool(N))
        if N and gcd(A, K) == 1:
            valuations = [K * valuation(x - n if j == 0 else x, 2)
                          + K*b + (K-1-j)*A
                          for j, (b, x) in enumerate(zip(B, xs))
                          if j != 0 or x != n]
            need(valuation(N, 2) == min(valuations), "distinct-valuation formula")
            rec["v2"] = valuation(N, 2)
        if K > 1:
            dl, du = square_bounds(llo-n, lhi-n)
            # Parseval: other eigenvalue square sum is
            # K*((y0-n)^2+sum_{j>0} yj^2) - (lambda0-n)^2.
            energy = (xs[0]-n)**2 + sum(square_bounds(*v)[1] for v in y[1:])
            Rhi = K*energy - dl
            need(Rhi >= 0, "Parseval upper bound")
            H2 = 2**(2*A*(K-1)) * du * (Rhi / (K-1))**(K-1)
            need(N*N <= H2, "all-conjugate upper bound")
            if N:
                div = F(2)**valuation(N, 2) * F(mu)**valuation(N, mu)
                rec["height_strict"] = H2 < div*div
                ratio = H2 / (div*div)
                scaled = ratio * 2**64
                rounded = F(-(-scaled.numerator // scaled.denominator), 2**64)
                need(rounded >= ratio, "outward rounded reported height")
                rec["height_ratio_squared_upper"] = str(rounded)
        records.append(rec)
    return dict(name=name, word=w, mu=mu, c=c, D=D, x0=str(xs[0]),
                q=q, ordinary=ordinary, shifts=records)


def odd_word(mu, c, start):
    w, x = [], start
    for _ in range(100):
        z, a = mu*x+c, 0
        need(z != 0, "nonzero odd transition")
        while z % 2 == 0:
            z //= 2
            a += 1
        w.append(a)
        x = z
        if x == start:
            return w
    raise RuntimeError("control not closed")


def norm_only_test():
    # One declared coprime total, not an expanding census.
    K, A, D = 8, 13, 1631
    need(D == 7*233, "factorization")
    tried = 0
    for cuts in combinations(range(1, A), K-1):
        w = [b-a for a, b in zip((0,)+cuts, cuts+(A,))]
        B = (0,) + cuts
        sx = sum(2**b * X**(K-1-j) for j, b in enumerate(B))
        tried += 1
        # A factor over each residue field suffices for squarefree D.
        factors = []
        for p in (7, 233):
            h = sp.gcd(sp.Poly(X**K-2**A, X, modulus=p),
                       sp.Poly(sx, X, modulus=p))
            if h.degree() == 0:
                break
            factors.append(str(h.as_expr()))
        if len(factors) == 2 and int(sx.subs(X, 3)) % D:
            norm = int(sp.resultant(X**K-2**A, sx, X))
            need(norm % D == 0, "norm-only witness")
            return dict(K=K, A=A, D=D, word=w, tested_before_witness=tried,
                        S=int(sx.subs(X, 3)), norm=norm, factors=factors)
    return dict(K=K, A=A, D=D, tested=tried, witness=None)


def scope_tests():
    # Even-multiplier counterexample to unrestricted integrality equivalence.
    _, _, _, _, xs, t, _, _, _ = source([1, 2], 2, 1)
    need(xs == [F(1), F(3, 2)] and t == [F(1), F(3)], "even mu control")
    even_labels = list(map(str, xs))
    # Formal rank-two algebra differs from the real-root ring Z[4]=Z.
    K, A, _, D, xs, _, T, SX, f = source([1, 3])
    need(D == 7 and SX.subs(X, 3) == 5 and T.subs(X, 4) == 6,
         "real component counterexample")
    need(frac(sp.resultant(f, T, X)) == F(12, 7), "formal algebra norm")
    need((xs[0]**2 - (F(2)*xs[1]/4)**2) == F(-3, 28),
         "even-degree circulant sign")
    # A rational 2x2 minor of the weighted 3x3 circulant is not its determinant.
    K, A, _, _, xs, t, T, SX, f = source([1, 1, 3])
    minor = t[0]**2 - t[1]*t[2]/2**A
    full = frac(sp.resultant(f, T, X)) / 2**(A*(K-1))
    need(minor == F(-3, 4) and full == F(9, 80), "minor/full distinction")
    _, _, _, _, xs0, _, T0, SX0, f0 = source([1, 2, 3, 2])
    need(len(set(xs0)) == 4 and T0 != 0 and T0.subs(X,-4) == 0 and
         sp.resultant(f0, T0, X) == 0, "primitive zero algebra norm")
    # Composite quotient: Z[X]/(X^2-128,X-3) = Z/119.
    need(7*17 == 2**7-3**2, "closing ideal not prime")
    # Gcd(A,K)=1 gives pi=theta^u*2^v with pi^K=2.
    residue_checks = []
    residue_cases = [([1,1,3],3,1), ([1,2,2,2,2,2],3,1), ([1,6],3,1)]
    residue_cases += [(odd_word(mu,c,start),mu,c) for mu,c,start in
                     [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,1,-5),(3,1,-17)]]
    for w, mu, c in residue_cases:
        K,A,B,D,xs,t,T,SX,f = source(w,mu,c)
        u,v,g = sp.gcdex(A,K)
        u,v,g = int(u),int(v),int(g)
        need(g == 1 and u*A+v*K == 1, "Bezout")
        d = abs(D)
        r = pow(mu,u,d)*pow(2,v,d) % d
        need(pow(r,K,d) == 2 % d and pow(r,A,d) == mu % d, "uniformizer reduction")
        red = c*sum(pow(r,A*(K-1-j),d)*pow(2,b,d) for j,b in enumerate(B)) % d
        need(red == int(SX.subs(X,mu)) % d, "closing membership is evaluation")
        residue_checks.append(dict(word=w,mu=mu,c=c,D=D,u=u,v=v,pi_image=r,
                                   S_residue=red,ordinary=all(x.denominator==1 for x in xs)))
    return dict(even_mu_labels=even_labels, minor=str(minor), full=str(full),
                primitive_zero_norm_labels=list(map(str,xs0)),
                residue_checks=residue_checks)


def main():
    out = {"scope": scope_tests(), "norm_only": norm_only_test()}
    cases = []
    for mu,c,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),
                       (3,1,-5),(3,1,-17),(3,1,1)]:
        cases.append(shifted_tests(f"{mu}x{c:+} through {start}",odd_word(mu,c,start),mu,c))
    for name,w in [("19/5",[1,1,3]),("5/7",[1,3]),("1805/1319",[1,2,2,2,2,2])]:
        cases.append(shifted_tests(name,w,3,1))
        q = source(w)[4][0].denominator
        cases.append(shifted_tests(name+" clearing",w,3,q))
    cases.append(shifted_tests("coprime norm-only",out["norm_only"]["word"],3,1))
    out["shifted"] = cases
    (Path(__file__).resolve().parents[1]/"output"/"first_tests.json").write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps({"scope":out["scope"],"norm_only":out["norm_only"],
        "shifted":[{k:v for k,v in case.items() if k != "shifts"} |
                   {"shifts":[{k:v for k,v in row.items() if k != "height_ratio_squared_upper"}
                              for row in case["shifts"]]} for case in cases]},indent=2))


if __name__ == "__main__":
    main()
