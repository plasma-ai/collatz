#!/usr/bin/env python3
"""Independent legs C, D, E and F for the L13484 refutation review.

Leg C, claim (ii) in its 3x+d integer form on the census range of the frozen
  evidence (k = 6..9, m = 3..13). Cycles come from composing the circuit
  recurrence (R) with exact Fractions, one Lyndon word per necklace, and are
  confirmed by iterating the actual 3x+d map for one period. The leg counts
  cases per word (with rotations, the frozen evidence's unit) and per cycle,
  and measures whether the additive d-term alone decides each case.
Leg D, rigidity of F = A / (1 - 2^m1 Y^m) on every Lyndon word of period
  2..14, by two primitives other than flint's polynomial gcd: the rank of the
  Hankel matrix of the coefficients 2^z_j (Kronecker), and sympy's polynomial
  gcd. It also checks, in the claim's own coordinates, that the system
  "q in Lam_r and every gamma_n(q) = 0" has rank min(2r+1, deg D), so that it
  has no nonzero solution exactly when 2r+1 <= deg D.
Leg E, the words with deg D < m: a kernel vector with every gamma_n = 0 and
  2r < m exists, so I_0 = 0; records whether claim (i)'s 3x+d inequality
  holds there anyway.
Leg F, the "Size of the bound" sentence in its own units, k = 6..4000.

All arithmetic is exact except the logarithms of legs C and F, which are
cross-checks at 400 and 200 bits. Exit status 0 means no failure was found.
"""

import sys
from fractions import Fraction
from math import gcd

import mpmath
import sympy

CENSUS_K = range(6, 10)
CENSUS_M = range(3, 14)
PERIODS = range(2, 15)


def lam_of(k: int) -> int:
    lam = 0
    while 2 ** (lam + 1) < 3**k:
        lam += 1
    return lam


def lyndon_words(m: int):
    for code in range(1, (1 << m) - 1):
        w = [(code >> (m - 1 - i)) & 1 for i in range(m)]
        if all(w < w[s:] + w[:s] for s in range(1, m)):
            yield w


def step(d: int, y: int) -> int:
    return (y >> 1) if y % 2 == 0 else (3 * y + d) >> 1


def compose_cycle(k: int, zeta: list[int]):
    lam = lam_of(k)
    c = 3**k - 2**k
    A, B, E = 1, 0, 0
    for zt in zeta:
        A, B, E = 3**k * A, 3**k * B + c * 2**E, E + lam + zt
    if 2**E <= A:
        return None
    x = [Fraction(B, 2**E - A)]
    for zt in zeta[:-1]:
        x.append((3**k * x[-1] + c) / 2 ** (lam + zt))
    d = 1
    for xi in x:
        d = d * xi.denominator // gcd(d, xi.denominator)
    X = [int(xi * d) for xi in x]
    l = lam - k
    y = X[0]
    for i, zt in enumerate(zeta):
        if y != X[i] or y <= 0:
            return "mismatch"
        for _ in range(k):
            if y % 2 != 1:
                return "mismatch"
            y = step(d, y)
        for _ in range(l + zt):
            if y % 2 != 0:
                return "mismatch"
            y = step(d, y)
    if y != X[0]:
        return "mismatch"
    return d, X


def rank(rows: list[list[int]]) -> int:
    M = [[Fraction(v) for v in row] for row in rows]
    rk, ncols = 0, len(M[0])
    for col in range(ncols):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(rk + 1, len(M)):
            if M[i][col] != 0:
                f = M[i][col] / M[rk][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def leg_c() -> int:
    bad = mismatch = 0
    word_cases = cycle_cases = dterm_alone = xmin_alone = 0
    log_form_bad = 0
    mpmath.mp.prec = 400
    worst = None
    for k in CENSUS_K:
        lam = lam_of(k)
        eps = mpmath.mpf(k) * mpmath.log(3, 2) - lam
        for m in CENSUS_M:
            for w in lyndon_words(m):
                res = compose_cycle(k, w)
                if res is None:
                    continue
                if res == "mismatch":
                    mismatch += 1
                    continue
                d, X = res
                g = gcd(m, sum(w))
                xmin = min(X)
                r = 1
                while (2 * r + 1) ** 2 * 16**r <= 2**lam:
                    if 2 * r * g < m:
                        n = 2 * r + 1
                        rhs = 2 ** (lam * (3 * r + 1))
                        fac = 3 ** (n * k) * n**2 * 4**r
                        left = (xmin + d * n * 4**r) * fac
                        cycle_cases += 1
                        word_cases += m
                        bad += left <= rhs
                        dterm_alone += d * n * 4**r * fac > rhs
                        xmin_alone += xmin * fac > rhs
                        # the logarithmic form of (ii), d-scaled, at 400 bits
                        lhs_log = mpmath.log(xmin + d * n * 4**r, 2)
                        rhs_log = (lam - 2 - 2 * eps) * r - eps - 2 * mpmath.log(n, 2)
                        log_form_bad += not (lhs_log > rhs_log)
                        ratio = mpmath.log(left, 2) - mpmath.log(rhs, 2)
                        if worst is None or ratio < worst[0]:
                            worst = (ratio, k, w, r, d, xmin)
                    r += 1
    print(f"C: census k=6..9, m=3..13: {cycle_cases} cases over cycles, {word_cases} over words")
    print(f"   composed cycles failing the iteration check: {mismatch}")
    print(f"   claim (ii) integer form failures: {bad}; log form failures: {log_form_bad}")
    print(f"   cases decided by the d-term alone (x_min set to 0): {dterm_alone} of {cycle_cases}")
    print(f"   cases decided by the x_min term alone (d-term dropped): {xmin_alone} of {cycle_cases}")
    print(f"   least margin log2(left/right) = {mpmath.nstr(worst[0], 8)} at k={worst[1]} "
          f"word={worst[2]} r={worst[3]} d={worst[4]} x_min={worst[5]}")
    return bad + mismatch + log_form_bad


def leg_d() -> int:
    y = sympy.symbols("y")
    fails = 0
    lyndon = words = below_lyndon = below_words = attained = 0
    examples = []
    rank_checks = 0
    for m in PERIODS:
        for w in lyndon_words(m):
            m1 = sum(w)
            Mq = m // gcd(m, m1)
            pre = [0]
            for b in w:
                pre.append(pre[-1] + b)

            def z(j: int) -> int:
                return (j // m) * m1 + pre[j % m]

            # Kronecker: rank of the (m+1) x (m+1) Hankel section
            hank = rank([[2 ** z(i + j) for j in range(m + 1)] for i in range(m + 1)])
            A = sympy.Poly([2 ** pre[j] for j in reversed(range(m))], y, domain="QQ")
            B = sympy.Poly([-(2**m1)] + [0] * (m - 1) + [1], y, domain="QQ")
            degD = m - sympy.gcd(A, B).degree()
            lyndon += 1
            words += m
            if hank != degD:
                fails += 1
                print(f"   Hankel/gcd disagree on {w}: {hank} vs {degD}")
            if degD < 1 or degD % Mq:
                fails += 1
                print(f"   rigidity fails on {w}: deg D = {degD}, M = {Mq}")
            if degD < m:
                below_lyndon += 1
                below_words += m
                if len(examples) < 4:
                    examples.append((w, m, m1, Mq, degD))
            attained += degD == Mq
            # the system of (Rg) in the claim's own coordinates
            for r in range(1, m // 2 + 2):
                rows = [[2 ** z(nn - i) for i in range(2 * r + 1)]
                        for nn in range(2 * r + 1, 2 * r + 1 + m)]
                rank_checks += 1
                if rank(rows) != min(2 * r + 1, degD):
                    fails += 1
                    print(f"   kernel rank formula fails on {w} at r={r}")
    print(f"D: {lyndon} Lyndon words ({words} words with rotations), periods 2..14")
    print(f"   Hankel rank = reduced denominator degree, a positive multiple of m/gcd(m,m1): "
          f"{'all' if fails == 0 else 'NOT all'}")
    print(f"   (Rg) system rank = min(2r+1, deg D): {rank_checks} checks")
    print(f"   degree below m: {below_lyndon} Lyndon words ({below_words} with rotations)")
    print(f"   degree equal to m/gcd(m,m1): {attained} Lyndon words")
    for ex in examples:
        print(f"   example word={ex[0]} m={ex[1]} m1={ex[2]} M={ex[3]} deg D={ex[4]}")
    return fails


def leg_e() -> int:
    """Words whose reduced denominator D has degree below m: with 2r between
    deg D and m - 1 the vector of D's coefficients lies in Lam_r with every
    gamma_n = 0, so I_0 = 0 and the proof gives nothing; record whether the
    3x+d form of claim (i)'s inequality holds there anyway."""
    y = sympy.symbols("y")
    fails = cases = holds = 0
    for m in PERIODS:
        for w in lyndon_words(m):
            m1 = sum(w)
            pre = [0]
            for b in w:
                pre.append(pre[-1] + b)
            A = sympy.Poly([2 ** pre[j] for j in reversed(range(m))], y, domain="QQ")
            B = sympy.Poly([-(2**m1)] + [0] * (m - 1) + [1], y, domain="QQ")
            D = sympy.Poly(sympy.quo(B, sympy.gcd(A, B)), y, domain="QQ")
            if D.degree() >= m:
                continue
            coeffs = list(reversed(D.all_coeffs()))  # constant term first
            den = 1
            for cf in coeffs:
                den = den * int(sympy.fraction(cf)[1]) // gcd(den, int(sympy.fraction(cf)[1]))
            base = [int(cf * den) for cf in coeffs]
            for k in range(2, 13):
                res = compose_cycle(k, w)
                if res is None or res == "mismatch":
                    continue
                d, X = res
                lam = lam_of(k)
                c = 3**k - 2**k

                def z(j: int) -> int:
                    return (j // m) * m1 + pre[j % m]

                for r in range(1, m):
                    if not (D.degree() <= 2 * r < m):
                        continue
                    n = 2 * r + 1
                    q = base + [0] * (n - len(base))
                    in_lam = all(sum(q[i] << z(nn - i) for i in range(n)) == 0
                                 for nn in range(2 * r + 1, 3 * r + 1))
                    gam = [sum(q[i] << z(3 * r + 1 + nn - i) for i in range(n)) for nn in range(m)]
                    p = [sum(q[i] << z(nn - i) for i in range(nn + 1)) for nn in range(n)]
                    x0 = X[0]
                    i0 = (x0 * sum(q[i] * 3 ** (k * (n - i)) * 2 ** (lam * i) for i in range(n))
                          + d * c * sum(p[j] * 3 ** (k * (2 * r - j)) * 2 ** (lam * j) for j in range(n)))
                    cases += 1
                    if not (in_lam and not any(gam) and i0 == 0):
                        fails += 1
                        print(f"   E: expected I_0 = 0 on {w} k={k} r={r}")
                    norm = sum(abs(e) for e in q)
                    size = 3 ** (n * k) * norm * (x0 + d * n * 2 ** z(2 * r))
                    holds += size > 2 ** (lam * (3 * r + 1) + z(r + 1))
    print(f"E: {cases} cases with deg D <= 2r < m: q from D lies in Lam_r, every gamma_n = 0, "
          f"I_0 = 0 ({'all' if fails == 0 else 'NOT all'})")
    print(f"   claim (i)'s inequality (3x+d form) holds anyway in {holds} of {cases}")
    return fails


def leg_f() -> int:
    """The 'Size of the bound' sentence in its own units: for each k, the
    largest r with (2r+1)^2 16^r <= 2^lam (exact integers) and the right side
    of (ii) there; report (lam^2/4 - RHS) / (lam log2 lam)."""
    mpmath.mp.prec = 200
    lo = hi = None
    fails = 0
    for k in range(6, 4001):
        lam = lam_of(k)
        eps = mpmath.mpf(k) * mpmath.log(3, 2) - lam
        r = 0
        while (2 * r + 3) ** 2 * 16 ** (r + 1) <= 2**lam:
            r += 1
        if r == 0:
            continue
        rhs = (lam - 2 - 2 * eps) * r - eps - 2 * mpmath.log(2 * r + 1, 2)
        dev = (mpmath.mpf(lam) ** 2 / 4 - rhs) / (lam * mpmath.log(lam, 2))
        fails += not (rhs < mpmath.mpf(lam) ** 2 / 4)
        lo = dev if lo is None else min(lo, dev)
        hi = dev if hi is None else max(hi, dev)
    print(f"F: k = 6..4000: (lam^2/4 - RHS at largest r) / (lam log2 lam) lies in "
          f"[{mpmath.nstr(lo, 6)}, {mpmath.nstr(hi, 6)}]; RHS < lam^2/4 throughout: {fails == 0}")
    return fails


def main() -> int:
    fails = leg_c() + leg_d() + leg_e() + leg_f()
    print("NO FAILURE FOUND" if fails == 0 else f"{fails} FAILURES")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
